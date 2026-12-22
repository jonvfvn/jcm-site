"""Export the CV source as a PDF using headless Chrome or Chromium."""
import shutil
import subprocess
import time
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path(__file__).with_name("cv-source.html")
FONTS = Path(__file__).with_name("fonts")
CV = ROOT / "site" / "cv"
BASENAME = "Jonathan-Carson-McGeary-CV"
CHROME_NAMES = ("google-chrome", "chromium", "chromium-browser", "chrome")


def find_chrome() -> str:
    for name in CHROME_NAMES:
        path = shutil.which(name)
        if path:
            return path
    raise SystemExit("Chrome or Chromium is required to export the CV PDF.")


def wait_for_pdf(pdf: Path, process: subprocess.Popen[bytes], timeout_s: float = 30) -> None:
    deadline = time.time() + timeout_s
    last_size = -1
    stable_reads = 0
    while time.time() < deadline:
        if pdf.exists():
            size = pdf.stat().st_size
            if size > 0 and size == last_size:
                stable_reads += 1
                if stable_reads >= 3:
                    return
            else:
                stable_reads = 0
            last_size = size
        if process.poll() is not None:
            return
        time.sleep(0.2)
    raise SystemExit("Timed out waiting for Chrome to write the CV PDF.")


def stop_chrome(process: subprocess.Popen[bytes]) -> None:
    if process.poll() is not None:
        return
    process.terminate()
    try:
        process.wait(timeout=5)
    except subprocess.TimeoutExpired:
        process.kill()
        process.wait(timeout=5)


def main() -> None:
    chrome = find_chrome()
    with TemporaryDirectory(prefix="jcm-cv-") as directory:
        temp = Path(directory)
        source = temp / f"{BASENAME}.html"
        source.write_bytes(SOURCE.read_bytes())
        if FONTS.is_dir():
            shutil.copytree(FONTS, temp / "fonts")
        pdf = temp / f"{BASENAME}.pdf"
        process = subprocess.Popen(
            [
                chrome,
                "--headless=new",
                "--disable-gpu",
                "--no-first-run",
                "--no-default-browser-check",
                "--no-pdf-header-footer",
                f"--print-to-pdf={pdf}",
                source.as_uri(),
            ]
        )
        try:
            wait_for_pdf(pdf, process)
        finally:
            stop_chrome(process)
        if not pdf.exists() or pdf.stat().st_size == 0:
            raise SystemExit("Chrome did not produce a CV PDF.")
        (CV / f"{BASENAME}.pdf").write_bytes(pdf.read_bytes())


if __name__ == "__main__":
    main()
