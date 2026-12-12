"""Build a newly authored exam. Bootstrap a verified compiler only if needed."""
import hashlib
import io
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.request
import zipfile

VERSION = "0.17.0"
# SHA-256 digests from the Tectonic release assets.
ASSETS = {
    "aarch64-apple-darwin.tar.gz": "a3f1cac7c5678f01661a92212f58480ae3b0634115d880dbc59e2953ded45667",
    "aarch64-unknown-linux-musl.tar.gz": "b10954a95404f3ab2328d2fa59a5ebab8e657f893fab096f98be8db7c0c979b8",
    "x86_64-apple-darwin.tar.gz": "7c90ef5b6ddb1eb1937e4337add5237b79338e4b9676459fa91187d24d6cdf80",
    "x86_64-pc-windows-msvc.zip": "f61ce51f0b0ade1015b7de7ef368541c5424e9756ecbd0d7af97d6d48030845f",
    "x86_64-unknown-linux-musl.tar.gz": "8533d07f9ccbd7a65824b9e0459041bca34af1eb33daba48f59215593753a3b7",
}


def bootstrap():
    arch = platform.machine().lower()
    arch = {"arm64": "aarch64", "amd64": "x86_64"}.get(arch, arch)
    suffix = {"Linux": "unknown-linux-musl.tar.gz", "Darwin": "apple-darwin.tar.gz",
              "Windows": "pc-windows-msvc.zip"}.get(platform.system())
    asset = f"{arch}-{suffix}"
    if asset not in ASSETS:
        sys.exit("Install TeX Live or Tectonic for this platform and rerun.")
    url = (f"https://github.com/tectonic-typesetting/tectonic/releases/download/"
           f"tectonic%40{VERSION}/tectonic-{VERSION}-{asset}")
    print(f"Fetching Tectonic {VERSION} for {arch}", flush=True)
    with urllib.request.urlopen(url, timeout=90) as response:
        data = response.read()
    if hashlib.sha256(data).hexdigest() != ASSETS[asset]:
        sys.exit("Tectonic archive checksum mismatch. Download discarded.")
    if asset.endswith(".zip"):
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            binary = archive.read("tectonic.exe")
    else:
        with tarfile.open(fileobj=io.BytesIO(data)) as archive:
            binary = archive.extractfile("tectonic").read()
    return binary


def build(source):
    source = source.resolve(strict=True)
    if source.suffix.lower() != ".tex":
        sys.exit("Expected a .tex file")
    with tempfile.TemporaryDirectory() as tmp:
        engine = shutil.which("pdflatex")
        if engine:
            cmd = [engine, "-no-shell-escape", "-halt-on-error", "-interaction=nonstopmode"]
            runs = 2
        else:
            engine = shutil.which("tectonic")
            if not engine:
                exe = Path(tmp) / ("tectonic.exe" if sys.platform == "win32" else "tectonic")
                exe.write_bytes(bootstrap())
                exe.chmod(0o700)
                engine = str(exe)
            cmd = [engine, "--untrusted", "--keep-logs"]
            runs = 1
        for _ in range(runs):
            subprocess.run([*cmd, "./" + source.name], cwd=source.parent, check=True)
    log = source.with_suffix(".log").read_text(errors="replace")
    for line in log.splitlines():
        if any(s in line for s in ("Overfull", "Missing character", "undefined references", "Rerun to")):
            print(line, file=sys.stderr)
    print(source.with_suffix(".pdf").resolve(strict=True))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 build.py exam.tex")
    build(Path(sys.argv[1]))
