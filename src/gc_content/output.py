"""Presentation and output helpers."""
from typing import Iterable, Dict, Optional
import csv
import sys


def display_results(per_seq: Iterable[Dict], global_stats: Dict) -> None:
    """Print a simple table to stdout.

    Columns: header, length, valid, invalid, gc%%
    """
    headers = ["Header", "Length", "Valid", "Invalid", "GC%"]
    print("\t".join(headers))
    for rec in per_seq:
        gc_fmt = "NA" if rec["gc"] is None else f"{rec['gc']:.2f}"
        print(f"{rec['header']}\t{rec['length']}\t{rec['valid']}\t{rec['invalid']}\t{gc_fmt}")
    print()
    g_gc = "NA" if global_stats.get("global_gc") is None else f"{global_stats['global_gc']:.2f}"
    print(f"Total sequences: {global_stats.get('total_sequences',0)}")
    print(f"Total length: {global_stats.get('total_length',0)}")
    print(f"Total valid bases: {global_stats.get('total_valid',0)}")
    print(f"Total invalid bases: {global_stats.get('total_invalid',0)}")
    print(f"Global GC%: {g_gc}")


def write_output(path: str, per_seq: Iterable[Dict], global_stats: Dict, delimiter: str = "\t") -> None:
    """Write results to a delimited file (default TSV)."""
    with open(path, "w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh, delimiter=delimiter)
        writer.writerow(["Header", "Length", "Valid", "Invalid", "GC%"])
        for rec in per_seq:
            gc_fmt = "NA" if rec["gc"] is None else f"{rec['gc']:.2f}"
            writer.writerow([rec["header"], rec["length"], rec["valid"], rec["invalid"], gc_fmt])
        writer.writerow([])
        writer.writerow(["Total sequences", global_stats.get("total_sequences")])
        writer.writerow(["Total length", global_stats.get("total_length")])
        writer.writerow(["Total valid bases", global_stats.get("total_valid")])
        writer.writerow(["Total invalid bases", global_stats.get("total_invalid")])
        g_gc = "NA" if global_stats.get("global_gc") is None else f"{global_stats['global_gc']:.2f}"
        writer.writerow(["Global GC%", g_gc])
