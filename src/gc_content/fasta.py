"""Utilities to read FASTA files into (header, sequence) tuples.

Simple, robust reader that ignores empty lines and concatenates sequence lines
for each header. Sequences are returned upper-cased.
"""
from typing import Iterator, Tuple


def read_fasta(path: str) -> Iterator[Tuple[str, str]]:
    """Yield (header, sequence) tuples from a FASTA file.

    Header does NOT include the leading '>' character.
    """
    header = None
    seq_lines = []
    with open(path, "r", encoding="utf-8") as fh:
        for raw in fh:
            line = raw.rstrip("\n\r")
            if not line:
                continue
            if line.startswith(">"):
                if header is not None:
                    yield header, "".join(seq_lines).upper()
                header = line[1:].strip()
                seq_lines = []
            else:
                seq_lines.append(line.strip())
        if header is not None:
            yield header, "".join(seq_lines).upper()
