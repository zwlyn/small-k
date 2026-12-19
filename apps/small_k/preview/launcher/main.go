// Small-K preview bootstrapper: extracts pinned Pipecat source, provisions Python,
// and launches the real Python/Tk app. API keys are never read by this process.
package main

import (
	"archive/zip"
	"bufio"
	"bytes"
	_ "embed"
	"fmt"
	"io"
	"os"
	"os/exec"
	"path/filepath"
	"strings"
)

//go:embed payload.zip
var payload []byte

const version = "0.1.0-8a644614"

func main() {
	if err := run(); err != nil {
		fmt.Println("\nSetup failed:", err)
		fmt.Println("Press Enter to close.")
		_, _ = bufio.NewReader(os.Stdin).ReadString('\n')
		os.Exit(1)
	}
}

func run() error {
	cache, err := os.UserCacheDir()
	if err != nil {
		return err
	}
	root := filepath.Join(cache, "SmallKPreview", version)
	if err := os.MkdirAll(root, 0700); err != nil {
		return err
	}
	fmt.Println("Small-K Pipecat Preview", version)
	fmt.Println("Adult testing only. No API key is saved or passed to this launcher.")
	fmt.Println("Working directory:", root)
	lock := filepath.Join(root, "setup.lock")
	lf, err := os.OpenFile(lock, os.O_CREATE|os.O_EXCL|os.O_WRONLY, 0600)
	if err != nil {
		return fmt.Errorf("another setup may be running. If no preview is running, remove %s and retry: %w", lock, err)
	}
	lf.Close()
	// The lock covers installation and the active session. Release on normal exit.
	defer os.Remove(lock)
	if _, err := os.Stat(filepath.Join(root, "payload.ok")); err != nil {
		fmt.Println("Extracting the pinned Pipecat source and uv runtime installer...")
		if err := extract(root, payload); err != nil {
			return err
		}
		if err := os.WriteFile(filepath.Join(root, "payload.ok"), []byte(version), 0600); err != nil {
			return err
		}
	}
	uv := filepath.Join(root, "uv.exe")
	source := filepath.Join(root, "source")
	venv := filepath.Join(root, "venv")
	python := filepath.Join(venv, "Scripts", "python.exe")
	env := append(os.Environ(), "UV_NATIVE_TLS=true", "PYTHONUTF8=1",
		"PYTHONIOENCODING=utf-8", "SETUPTOOLS_SCM_PRETEND_VERSION_FOR_PIPECAT_AI=0.0.0+smallk.8a644614")
	if _, err := os.Stat(python); err != nil {
		fmt.Println("Preparing Python 3.12. First launch requires network access.")
		if err := command(root, env, uv, "venv", "--python", "3.12", venv); err != nil {
			return err
		}
	}
	baseMarker := filepath.Join(root, "base.ok")
	if _, err := os.Stat(baseMarker); err != nil {
		fmt.Println("Installing Pipecat from bundled source and its core Python dependencies...")
		if err := command(source, env, uv, "pip", "install", "--python", python, "."); err != nil {
			return err
		}
		if err := command(root, env, python, "-c", "import tkinter,pipecat; from pipecat.pipeline.worker import PipelineWorker"); err != nil {
			return fmt.Errorf("Python environment failed the import check: %w", err)
		}
		if err := os.WriteFile(baseMarker, []byte(version), 0600); err != nil {
			return err
		}
	}
	reader := bufio.NewReader(os.Stdin)
	fmt.Println("\n1. Text preview (fast start)")
	fmt.Println("2. Voice preview + text (first launch installs FunASR, Kokoro, PyAudio)")
	fmt.Println("3. Exit")
	fmt.Print("Choose [1/2/3, default 1]: ")
	selected, _ := reader.ReadString('\n')
	selected = strings.TrimSpace(selected)
	if selected == "3" {
		return nil
	}
	args := []string{filepath.Join(source, "apps", "small_k", "preview", "app.py")}
	if selected == "2" {
		voiceMarker := filepath.Join(root, "voice.ok")
		if _, err := os.Stat(voiceMarker); err != nil {
			fmt.Println("Preparing local voice dependencies; downloads may be large.")
			if err := command(source, env, uv, "pip", "install", "--python", python, ".[funasr,kokoro,local]"); err != nil {
				fmt.Println("Voice setup failed; launching text preview instead. Restart and choose 2 to retry.")
			} else if err := command(root, env, python, "-c", "from pipecat.services.funasr.stt import FunASRSTTService; from pipecat.services.kokoro.tts import KokoroTTSService; from pipecat.transports.local.audio import LocalAudioTransport"); err != nil {
				fmt.Println("Voice import check failed; launching text preview instead.")
			} else {
				if err := os.WriteFile(voiceMarker, []byte(version), 0600); err != nil {
					return err
				}
				args = append(args, "--voice")
			}
		} else {
			args = append(args, "--voice")
		}
	}
	fmt.Println("Launching Small-K desktop preview. API key is entered in the app.")
	return command(root, env, python, args...)
}

func command(dir string, env []string, program string, args ...string) error {
	cmd := exec.Command(program, args...)
	cmd.Dir, cmd.Env = dir, env
	cmd.Stdin, cmd.Stdout, cmd.Stderr = os.Stdin, os.Stdout, os.Stderr
	if err := cmd.Run(); err != nil {
		return fmt.Errorf("%s: %w", filepath.Base(program), err)
	}
	return nil
}

func extract(root string, data []byte) error {
	zr, err := zip.NewReader(bytes.NewReader(data), int64(len(data)))
	if err != nil {
		return err
	}
	for _, f := range zr.File {
		if strings.Contains(f.Name, "\\") {
			return fmt.Errorf("invalid archive path: %s", f.Name)
		}
		out := filepath.Join(root, filepath.FromSlash(f.Name))
		rel, err := filepath.Rel(root, out)
		if err != nil || rel == ".." || strings.HasPrefix(rel, ".."+string(filepath.Separator)) || filepath.IsAbs(rel) {
			return fmt.Errorf("invalid archive path: %s", f.Name)
		}
		if f.FileInfo().IsDir() {
			if err := os.MkdirAll(out, 0700); err != nil {
				return err
			}
			continue
		}
		if err := os.MkdirAll(filepath.Dir(out), 0700); err != nil {
			return err
		}
		src, err := f.Open()
		if err != nil {
			return err
		}
		dst, err := os.Create(out)
		if err != nil {
			src.Close()
			return err
		}
		_, cp := io.Copy(dst, src)
		dc := dst.Close()
		sc := src.Close()
		if cp != nil {
			return cp
		}
		if dc != nil {
			return dc
		}
		if sc != nil {
			return sc
		}
	}
	return nil
}
