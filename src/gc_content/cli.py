"""Command-line interface for GC content analysis."""
from __future__ import annotations

import argparse
from typing import Optional
from .fasta import read_fasta
from .gc_calc import analyze_sequences
from .output import display_results, write_output


def parse_arguments(argv: Optional[list] = None):
    p = argparse.ArgumentParser(description="Calcular contenido GC de un archivo FASTA")
    p.add_argument("input_fasta", help="Archivo FASTA de entrada")
    p.add_argument("--output", "-o", help="Archivo de salida (TSV). Si no se especifica, no guarda.)")
    return p.parse_args(argv)


def main(argv: Optional[list] = None) -> int:
    args = parse_arguments(argv)
    seqs = list(read_fasta(args.input_fasta))
    if not seqs:
        print(f"No se encontraron secuencias en {args.input_fasta}")
        return 1
    per_seq, global_stats = analyze_sequences(seqs)
    display_results(per_seq, global_stats)
    if args.output:
        write_output(args.output, per_seq, global_stats)
        print(f"Resultados guardados en {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
