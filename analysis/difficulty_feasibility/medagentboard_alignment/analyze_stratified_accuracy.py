#!/usr/bin/env python3
"""Analyze MedAgentBoard per-item results stratified by difficulty.

This script:
1. Extracts MedAgentBoard logs from the downloaded zip
2. Parses per-item result JSONs (qid, predicted_answer, ground_truth)
3. Joins with difficulty stratification table
4. Calculates accuracy by difficulty tier for each model/method
5. Tests for difficulty-moderated MAS gains (RQ3)

Run after downloading MedAgentBoard_full_log.zip from Zenodo.
"""
from __future__ import annotations

import csv
import json
import os
import zipfile
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ZIP_FILE = HERE / "MedAgentBoard_full_log.zip"
STRATIFICATION_CSV = HERE / "medqa_difficulty_stratification.csv"
OUTPUT_CSV = HERE / "medqa_stratified_accuracy.csv"
EXTRACT_DIR = HERE / "medagentboard_logs"


def extract_medqa_logs() -> None:
    """Extract MedQA logs from the zip file."""
    if not ZIP_FILE.exists():
        raise FileNotFoundError(f"Zip file not found: {ZIP_FILE}")

    print(f"Extracting MedQA logs from {ZIP_FILE}...")
    EXTRACT_DIR.mkdir(exist_ok=True)

    with zipfile.ZipFile(ZIP_FILE, "r") as zf:
        # Extract only MedQA-related files
        medqa_files = [f for f in zf.namelist() if "medqa" in f.lower()]
        print(f"Found {len(medqa_files)} MedQA-related files")

        for file_path in medqa_files:
            zf.extract(file_path, EXTRACT_DIR)

    print(f"Extracted to {EXTRACT_DIR}")


def load_stratification() -> dict[str, dict]:
    """Load difficulty stratification table: qid -> {item_id, difficulty_tier, b_mean}."""
    strat = {}
    with STRATIFICATION_CSV.open() as f:
        for row in csv.DictReader(f):
            strat[row["qid"]] = {
                "item_id": int(row["item_id"]),
                "difficulty_tier": row["difficulty_tier"],
                "b_mean": float(row["b_mean"]),
            }
    return strat


def parse_result_json(json_path: Path) -> dict | None:
    """Parse a single result JSON file."""
    try:
        with json_path.open() as f:
            data = json.load(f)

        return {
            "qid": data.get("qid", ""),
            "predicted_answer": data.get("predicted_answer", ""),
            "ground_truth": data.get("ground_truth", ""),
            "model": data.get("case_history", {}).get("model", ""),
            "prompt_type": data.get("case_history", {}).get("prompt_type", ""),
        }
    except Exception as e:
        print(f"Error parsing {json_path}: {e}")
        return None


def collect_results() -> list[dict]:
    """Collect all per-item results from extracted logs."""
    results = []

    # Walk through extracted logs
    for root, dirs, files in os.walk(EXTRACT_DIR):
        for file_name in files:
            if file_name.endswith("-result.json"):
                json_path = Path(root) / file_name
                result = parse_result_json(json_path)
                if result:
                    # Extract model/method from directory structure
                    # Expected: medagentboard/logs/medqa/multiple_choice/{method}/{qid}-result.json
                    parts = json_path.parts
                    if "multiple_choice" in parts:
                        mc_idx = parts.index("multiple_choice")
                        if mc_idx + 1 < len(parts):
                            method = parts[mc_idx + 1]
                            result["method"] = method

                    results.append(result)

    return results


def calculate_stratified_accuracy(results: list[dict], strat: dict[str, dict]) -> list[dict]:
    """Calculate accuracy by difficulty tier for each method."""
    # Group by (method, difficulty_tier)
    grouped = defaultdict(lambda: {"correct": 0, "total": 0})

    for result in results:
        qid = result["qid"]
        if qid not in strat:
            continue

        tier = strat[qid]["difficulty_tier"]
        method = result.get("method", "unknown")
        is_correct = result["predicted_answer"] == result["ground_truth"]

        key = (method, tier)
        grouped[key]["total"] += 1
        if is_correct:
            grouped[key]["correct"] += 1

    # Build output table
    output = []
    for (method, tier), stats in sorted(grouped.items()):
        accuracy = 100 * stats["correct"] / stats["total"] if stats["total"] > 0 else 0
        output.append({
            "method": method,
            "difficulty_tier": tier,
            "n_items": stats["total"],
            "n_correct": stats["correct"],
            "accuracy_pct": round(accuracy, 2),
        })

    return output


def write_output(output: list[dict]) -> None:
    """Write stratified accuracy table to CSV."""
    print(f"Writing {len(output)} rows to {OUTPUT_CSV}...")

    with OUTPUT_CSV.open("w", newline="") as f:
        fieldnames = ["method", "difficulty_tier", "n_items", "n_correct", "accuracy_pct"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(output)

    print(f"Done. Stratified accuracy written to {OUTPUT_CSV}")

    # Print summary
    from collections import defaultdict
    by_method = defaultdict(list)
    for row in output:
        by_method[row["method"]].append(row)

    print(f"\nAccuracy by method and difficulty tier:")
    print(f"{'Method':<30} {'Easy':<10} {'Medium':<10} {'Hard':<10}")
    print("-" * 60)

    for method in sorted(by_method.keys()):
        rows = by_method[method]
        accs = {r["difficulty_tier"]: r["accuracy_pct"] for r in rows}
        easy = accs.get("easy", 0)
        medium = accs.get("medium", 0)
        hard = accs.get("hard", 0)
        print(f"{method:<30} {easy:>8.1f}%  {medium:>8.1f}%  {hard:>8.1f}%")


def main():
    print("=" * 70)
    print("MedAgentBoard Stratified Accuracy Analysis")
    print("=" * 70)

    # Step 1: Extract logs
    if not EXTRACT_DIR.exists():
        extract_medqa_logs()
    else:
        print(f"Logs already extracted to {EXTRACT_DIR}")

    # Step 2: Load stratification
    strat = load_stratification()
    print(f"Loaded stratification for {len(strat)} items")

    # Step 3: Collect results
    results = collect_results()
    print(f"Collected {len(results)} per-item results")

    # Step 4: Calculate stratified accuracy
    output = calculate_stratified_accuracy(results, strat)

    # Step 5: Write output
    write_output(output)

    print("\n" + "=" * 70)
    print("Analysis complete")
    print("=" * 70)


if __name__ == "__main__":
    main()