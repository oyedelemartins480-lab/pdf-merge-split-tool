"""Merge PDFs or split one into single pages."""
import argparse
from pathlib import Path
from pypdf import PdfReader, PdfWriter


def merge(inputs, output):
    writer = PdfWriter()
    for path in inputs:
        writer.append(path)
    writer.write(output)


def split(source, folder):
    folder = Path(folder)
    folder.mkdir(exist_ok=True)
    out = []
    for i, page in enumerate(PdfReader(source).pages, 1):
        writer = PdfWriter()
        writer.add_page(page)
        out.append(folder / f"page-{i}.pdf")
        writer.write(out[-1])
    return out


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("merge")
    m.add_argument("inputs", nargs="+")
    m.add_argument("-o", "--output", default="merged.pdf")
    s = sub.add_parser("split")
    s.add_argument("source")
    s.add_argument("-d", "--folder", default="pages")
    a = p.parse_args()
    merge(a.inputs, a.output) if a.cmd == "merge" else split(a.source, a.folder)
    print("done")
