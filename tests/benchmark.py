"""Repeat the scanner's main accuracy test on public data.

    pip install pyarrow
    python tests/benchmark.py

Downloads one 5 MB file from Hugging Face: a Carnegie Mellon collection in which people, GPT-4o and Llama 3 each
continued the same texts (MIT license, huggingface.co/datasets/browndw/human-ai-parallel-corpus-mini).
Half of it was used to set the scanner's thresholds. The results below come from the other half.
"""
import io
import re
import sys
import urllib.request
import zlib
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills" / "signs-of-ai-writing" / "scripts"))
import scan  # noqa: E402

URL = ("https://huggingface.co/datasets/browndw/human-ai-parallel-corpus-mini/resolve/main/"
       "hape_mini-text.parquet")
WRITERS = {"human": "People", "gpt4": "GPT-4o", "llama": "Llama 3"}


def unseen(genre, number):
    """The same split as when the thresholds were set. Versions of one text always land in the same half."""
    return zlib.crc32(f"{genre}{number}".encode()) % 2 == 0


def kinds(text):
    return len(scan.analyze(text)["kinds"])


def main():
    from pyarrow import parquet

    with urllib.request.urlopen(URL, timeout=60) as reply:
        rows = parquet.read_table(io.BytesIO(reply.read())).to_pylist()
    texts = {writer: [] for writer in WRITERS}
    for row in rows:
        writer, genre, number = re.match(r"(.+?)_([a-z]+)_(\d+)", row["doc_id"]).groups()
        if unseen(genre, number) and len(row["text"].split()) >= 80:
            texts[writer].append(row["text"])
    print("Texts showing 3 or more kinds of sign")
    with Pool() as pool:
        for writer, name in WRITERS.items():
            flagged = sum(n >= 3 for n in pool.map(kinds, texts[writer], chunksize=20))
            print(f"  {name:8} {flagged:3} of {len(texts[writer])}  ({100 * flagged / len(texts[writer]):.1f}%)")


if __name__ == "__main__":
    main()
