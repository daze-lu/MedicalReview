#!/usr/bin/env python3
"""Map MedAgentBoard qids to ASTRAL item_ids and build the difficulty stratification table.

MedAgentBoard uses qids like "medqa_mc_001" to "medqa_mc_1273" (zero-padded, 1-indexed).
ASTRAL uses item_id 0-1272 (0-indexed) and source_item_id "q0" to "q1272".

This script:
1. Loads ASTRAL IRT scores (item_id -> b_mean)
2. Loads ASTRAL test items (item_id -> source_item_id, question)
3. Builds mapping: MedAgentBoard qid -> ASTRAL item_id
4. Joins with IRT difficulty scores
5. Outputs stratification table: qid, item_id, difficulty_tier, b_mean, source_item_id
"""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
IRT_CSV = HERE.parent / "medqa_external_irt_scores.csv"
TEST_JSONL = HERE / "medqa_test_items.jsonl"
OUTPUT_CSV = HERE / "medqa_difficulty_stratification.csv"


def parse_qid(qid: str) -> int | None:
    """Extract item number from MedAgentBoard qid (e.g., 'medqa_mc_001' -> 1)."""
    match = re.search(r"medqa_mc_(\d+)", qid)
    if match:
        return int(match.group(1))
    return None


def item_id_to_qid(item_id: int) -> str:
    """Convert ASTRAL item_id (0-indexed) to MedAgentBoard qid (1-indexed, zero-padded)."""
    return f"medqa_mc_{item_id + 1:03d}"


def qid_to_item_id(qid: str) -> int | None:
    """Convert MedAgentBoard qid to ASTRAL item_id (0-indexed)."""
    num = parse_qid(qid)
    if num is not None:
        return num - 1  # MedAgentBoard is 1-indexed, ASTRAL is 0-indexed
    return None


def load_irt_scores() -> dict[str, float]:
    """Load IRT scores: item_id -> b_mean."""
    scores = {}
    with IRT_CSV.open() as f:
        for row in csv.DictReader(f):
            scores[row["item_id"]] = float(row["b_mean"])
    return scores


def load_test_items() -> dict[str, dict]:
    """Load test items: item_id -> {source_item_id, question, options, answer}."""
    items = {}
    with TEST_JSONL.open() as f:
        for line in f:
            if line.strip():
                item = json.loads(line)
                items[str(item["item_id"])] = item
    return items


def assign_difficulty_tier(b_mean: float, t1: float, t2: float) -> str:
    """Assign difficulty tier based on IRT b_mean and tercile boundaries."""
    if b_mean <= t1:
        return "easy"
    elif b_mean <= t2:
        return "medium"
    else:
        return "hard"


def compute_terciles(b_values: list[float]) -> tuple[float, float]:
    """Compute tercile boundaries from sorted b_mean values."""
    b_sorted = sorted(b_values)
    n = len(b_sorted)
    t1 = b_sorted[n // 3]
    t2 = b_sorted[2 * n // 3]
    return t1, t2


def build_stratification_table() -> None:
    """Build the difficulty stratification table."""
    print("Loading data...")
    irt_scores = load_irt_scores()
    test_items = load_test_items()

    print(f"Loaded {len(irt_scores)} IRT scores")
    print(f"Loaded {len(test_items)} test items")

    # Compute tercile boundaries
    b_values = list(irt_scores.values())
    t1, t2 = compute_terciles(b_values)
    print(f"Tercile boundaries: T1={t1:.4f}, T2={t2:.4f}")

    # Build stratification table
    rows = []
    for item_id_str, b_mean in irt_scores.items():
        item_id = int(item_id_str)
        qid = item_id_to_qid(item_id)
        item = test_items.get(item_id_str, {})

        tier = assign_difficulty_tier(b_mean, t1, t2)

        rows.append({
            "qid": qid,
            "item_id": item_id,
            "source_item_id": item.get("source_item_id", ""),
            "b_mean": round(b_mean, 6),
            "difficulty_tier": tier,
            "question_preview": item.get("question", "")[:100],
            "answer": item.get("answer_idx", ""),
            "n_options": len(item.get("options", [])),
        })

    # Sort by item_id
    rows.sort(key=lambda r: r["item_id"])

    # Write CSV
    print(f"Writing {len(rows)} rows to {OUTPUT_CSV}...")
    with OUTPUT_CSV.open("w", newline="") as f:
        fieldnames = ["qid", "item_id", "source_item_id", "b_mean", "difficulty_tier",
                      "question_preview", "answer", "n_options"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Done. Stratification table written to {OUTPUT_CSV}")

    # Print summary
    from collections import Counter
    tier_counts = Counter(r["difficulty_tier"] for r in rows)
    print(f"\nDifficulty tier distribution:")
    for tier in ["easy", "medium", "hard"]:
        count = tier_counts[tier]
        pct = 100 * count / len(rows)
        print(f"  {tier}: {count} items ({pct:.1f}%)")


if __name__ == "__main__":
    build_stratification_table()