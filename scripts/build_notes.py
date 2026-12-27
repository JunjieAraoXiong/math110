"""Build selected Math 110 notes. Keep the last good PDFs if a build fails."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

NOTES = Path(__file__).resolve().parents[1] / "textbook" / "notes"
SOURCE = NOTES / "latex"


def build(source, out):
    pdf = out / source.with_suffix(".pdf").name
    # Omit volatile PDF metadata, including the trailer ID based on the temporary path.
    tex = r"\pdfinfoomitdate=1\pdftrailerid{}\input{" + source.name + "}"
    args = ["pdflatex", "-no-shell-escape", "-halt-on-error", "-file-line-error",
            "-interaction=nonstopmode", f"-output-directory={out}", f"-jobname={source.stem}", tex]
    for _ in range(2):
        proc = subprocess.run(args, cwd=SOURCE, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, text=True, errors="replace")
        if proc.returncode:
            raise RuntimeError(f"{source.name} failed\n" + "\n".join(proc.stdout.splitlines()[-22:]))
    if not pdf.exists() or not pdf.read_bytes().startswith(b"%PDF-"):
        raise RuntimeError(f"{source.name} produced no PDF")
    if "There were undefined references" in proc.stdout:
        raise RuntimeError(f"{source.name} has unresolved references")
    return pdf


def main():
    sources = {p.stem[6:]: p for p in sorted(SOURCE.glob("notes-[1-3][a-f].tex"))}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sections", nargs="*", help="Section codes such as 1c 3b. Default builds all.")
    args = parser.parse_args()
    keys = list(dict.fromkeys(s.lower() for s in args.sections)) or list(sources)
    if not keys or set(keys) - sources.keys():
        parser.error("Available sections: " + ", ".join(sources))
    if not shutil.which("pdflatex"):
        parser.error("Install a TeX distribution providing pdflatex.")
    with tempfile.TemporaryDirectory(dir=NOTES, prefix=".build-") as tmp:
        out = Path(tmp).resolve()
        with ThreadPoolExecutor(max_workers=4) as pool:
            jobs = [pool.submit(build, sources[k], out) for k in keys]
            pdfs = [job.result() for job in jobs]
        for pdf in pdfs:
            target = NOTES / pdf.name
            if target.is_file() and target.read_bytes() == pdf.read_bytes():
                print(f"Unchanged {pdf.name}")
                continue
            pdf.replace(target)
            print(f"Built {pdf.name}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, RuntimeError) as exc:
        sys.exit(str(exc))
