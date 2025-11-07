"""Functions to validate sequences and calculate GC content."""
from typing import Tuple, Dict, Iterable, List, Optional


VALID_BASES = set("ATGC")


def validate_sequence(seq: str) -> Tuple[str, int]:
    """Return a cleaned sequence (only valid bases, uppercased) and count of invalid bases.

    The cleaned sequence contains only A, T, G, C characters.
    """
    seq_up = seq.upper()
    valid_chars: List[str] = []
    invalid = 0
    for ch in seq_up:
        if ch in VALID_BASES:
            valid_chars.append(ch)
        else:
            invalid += 1
    return "".join(valid_chars), invalid


def calculate_gc(clean_seq: str) -> Optional[float]:
    """Calculate GC percentage for a sequence consisting only of valid bases.

    Returns None if sequence length is zero (no valid bases).
    """
    n = len(clean_seq)
    if n == 0:
        return None
    gc = sum(1 for b in clean_seq if b in ("G", "C"))
    return 100.0 * gc / n


def analyze_sequences(seqs: Iterable[Tuple[str, str]]) -> Tuple[List[Dict], Dict]:
    """Analyze an iterable of (header, raw_sequence) and return per-seq and global stats.

    Per-seq items are dicts with keys: header, length, valid, invalid, gc (float or None).
    Global dict contains totals and global_gc (float or None).
    """
    per_seq = []
    total_valid = 0
    total_gc_bases = 0
    total_invalid = 0
    total_length = 0

    for header, seq in seqs:
        total_length += len(seq)
        clean, invalid = validate_sequence(seq)
        valid = len(clean)
        gc_pct = calculate_gc(clean)
        gc_bases = 0 if gc_pct is None else int(round((gc_pct / 100.0) * valid))
        total_valid += valid
        total_invalid += invalid
        total_gc_bases += gc_bases

        per_seq.append({
            "header": header,
            "length": len(seq),
            "valid": valid,
            "invalid": invalid,
            "gc": gc_pct,
        })

    global_gc: Optional[float]
    if total_valid == 0:
        global_gc = None
    else:
        global_gc = 100.0 * total_gc_bases / total_valid

    global_stats = {
        "total_sequences": len(per_seq),
        "total_length": total_length,
        "total_valid": total_valid,
        "total_invalid": total_invalid,
        "global_gc": global_gc,
    }
    return per_seq, global_stats
