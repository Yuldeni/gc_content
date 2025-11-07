import os
from gc_content.gc_calc import validate_sequence, calculate_gc, analyze_sequences


def test_validate_sequence():
    clean, invalid = validate_sequence("ATGCRYS")
    assert clean == "ATGC"
    assert invalid == 3


def test_calculate_gc():
    assert calculate_gc("GCGC") == 100.0
    assert calculate_gc("ATAT") == 0.0
    assert calculate_gc("") is None


def test_analyze_sequences():
    seqs = [("seq1", "ATGCNN"), ("seq2", "GGCC")]
    per_seq, global_stats = analyze_sequences(seqs)
    # seq1: valid ATGC -> gc 50.0
    s1 = next(x for x in per_seq if x["header"] == "seq1")
    assert round(s1["gc"], 2) == 50.0
    # seq2: GGCC -> 100
    s2 = next(x for x in per_seq if x["header"] == "seq2")
    assert round(s2["gc"], 2) == 100.0
    # global: valid bases = 4 + 4 = 8, gc bases = 2 + 4 = 6 -> 75%
    assert round(global_stats["global_gc"], 2) == 75.0
