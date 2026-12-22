from pypdf import PdfReader, PdfWriter
from pdftool import merge, split


def test_merge_and_split(tmp_path):
    one = tmp_path / "one.pdf"
    w = PdfWriter()
    w.add_blank_page(200, 200)
    w.write(one)
    merge([one, one], tmp_path / "two.pdf")
    assert len(PdfReader(tmp_path / "two.pdf").pages) == 2
    assert len(split(tmp_path / "two.pdf", tmp_path / "p")) == 2
