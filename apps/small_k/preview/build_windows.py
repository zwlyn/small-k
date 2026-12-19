"""Build a Windows x64 bootstrapper from the local Git checkout and pinned uv zip.

The EXE contains original Pipecat source and the preview, but installs Python
and dependencies on first launch. No Windows runtime verification is implied.
"""
import argparse
import os
from pathlib import Path
import subprocess
import zipfile
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[3]
APP = ROOT / "apps/small_k/preview"
LAUNCHER = APP / "launcher"

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--uv-zip", type=Path, required=True)
    p.add_argument("--uv-license-dir", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--base-url", required=True, help="Private HTTPS OpenAI-compatible base URL")
    args = p.parse_args()
    parsed = urlsplit(args.base_url)
    if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise ValueError("Use an HTTPS base URL without credentials, query or fragment")
    output = args.output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    # Use only tracked framework files, excluding Git metadata, local caches and credentials.
    tracked = subprocess.check_output(["git", "ls-files", "-z", "--", "src", "pyproject.toml", "README.md", "LICENSE", "MANIFEST.in"], cwd=ROOT).decode().split("\0")
    payload = LAUNCHER / "payload.zip"
    try:
        with zipfile.ZipFile(payload, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
            with zipfile.ZipFile(args.uv_zip) as uv:
                z.writestr("uv.exe", uv.read("uv.exe"))
            z.writestr("source/apps/small_k/preview/api_base.txt", args.base_url.rstrip("/") + "\n")
            for license_file in args.uv_license_dir.glob("LICENSE*"):
                if license_file.is_file():
                    z.write(license_file, "uv-licenses/" + license_file.name)
            for name in tracked:
                if name and (ROOT / name).is_file():
                    z.write(ROOT / name, "source/" + name)
            for name in ("app.py", "engine.py", "__init__.py", "README.md"):
                z.write(APP / name, "source/apps/small_k/preview/" + name)
        env = dict(os.environ, GOOS="windows", GOARCH="amd64", CGO_ENABLED="0")
        subprocess.run(["go", "build", "-trimpath", "-ldflags=-s -w", "-o", str(output), "main.go"], cwd=LAUNCHER, env=env, check=True)
    finally:
        payload.unlink(missing_ok=True)
    print(output, output.stat().st_size)

if __name__ == "__main__":
    main()
