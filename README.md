# pdf-merge-split-tool

Combine and split PDFs.

## Run

```bash
pip install -r requirements.txt
python pdftool.py merge a.pdf b.pdf -o both.pdf
python pdftool.py split both.pdf
```

## Concepts practised

- Using a library
- Sub-commands with argparse

## Tests

```bash
pytest
```
