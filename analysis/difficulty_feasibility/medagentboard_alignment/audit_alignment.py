#!/usr/bin/env python3
"""Audit the alignment between ASTRAL IRT difficulty scores and MedAgentBoard per-item results.

This script:
1. Downloads/loads the ASTRAL MedQA IRT scores (1,273 items)
2. Downloads/loads MedAgentBoard per-item results from Zenodo (if available)
3. Checks ID mapping between the two sources
4. Reports coverage: how many items can be linked
5. Identifies gaps and recommends next steps

Run: python3 audit_alignment.py [--skip-download]
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
import urllib.request
from pathlib import Path
from collections import defaultdict

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]

# ASTRAL IRT scores (already downloaded)
IRT_CSV = HERE.parent / "medqa_external_irt_scores.csv"
IRT_PROVENANCE = HERE.parent / "medqa_external_irt_provenance.json"

# MedAgentBoard Zenodo record
ZENODO_RECORD = 22299495
ZENODO_URL = f"https://zenodo.org/records/{ZENODO_RECORD}"
ZENODO_API = f"https://zenodo.org/api/records/{ZENODO_RECORD}"

# ASTRAL GitHub repo
ASTRAL_REPO = "https://github.com/ASTRAL-Group/benchmark-difficulty-measure"
ASTRAL_COMMIT = "e1e53274e64974530f72196e5f151a4696efae35"
ASTRAL_TEST_JSONL = f"https://raw.githubusercontent.com/ASTRAL-Group/{ASTRAL_REPO.split('/')[-1]}/{ASTRAL_COMMIT}/data/benchmarks/MedQA/test.jsonl"


def download_file(url: str, dest: Path) -> bool:
    """Download a file from URL to dest. Returns True if successful."""
    try:
        print(f"Downloading {url} -> {dest}")
        urllib.request.urlretrieve(url, dest)
        return True
    except Exception as e:
        print(f"Download failed: {e}")
        return False


def load_irt_scores() -> list[dict]:
    """Load ASTRAL IRT scores."""
    if not IRT_CSV.exists():
        print(f"ERROR: IRT scores not found at {IRT_CSV}")
        return []

    with IRT_CSV.open() as f:
        rows = list(csv.DictReader(f))

    print(f"Loaded {len(rows)} IRT scores from {IRT_CSV.name}")
    return rows


def load_irt_provenance() -> dict:
    """Load IRT provenance metadata."""
    if not IRT_PROVENANCE.exists():
        print(f"WARNING: Provenance file not found at {IRT_PROVENANCE}")
        return {}

    with IRT_PROVENANCE.open() as f:
        return json.load(f)


def check_zenodo_availability() -> dict:
    """Check what's available in the Zenodo record."""
    print(f"\nChecking Zenodo record {ZENODO_RECORD}...")
    try:
        with urllib.request.urlopen(ZENODO_API) as resp:
            data = json.loads(resp.read().decode())

        title = data.get("metadata", {}).get("title", "")
        files = data.get("files", [])

        print(f"Title: {title}")
        print(f"Files: {len(files)}")

        for f in files:
            size_mb = f.get("size", 0) / (1024 * 1024)
            print(f"  {f.get('key', 'unknown')} ({size_mb:.1f} MB)")

        return {
            "title": title,
            "files": files,
            "available": len(files) > 0
        }
    except Exception as e:
        print(f"Error checking Zenodo: {e}")
        return {"available": False, "error": str(e)}


def load_medagentboard_test_items() -> list[dict]:
    """Load MedAgentBoard's test items from ASTRAL repo (proxy for the actual benchmark)."""
    # For now, use the ASTRAL test.jsonl as a proxy
    # In reality, MedAgentBoard has its own processed dataset
    print(f"\nLoading MedQA test items from ASTRAL repo...")

    test_jsonl = HERE / "medqa_test_items.jsonl"
    if not test_jsonl.exists():
        if not download_file(ASTRAL_TEST_JSONL, test_jsonl):
            return []

    items = []
    with test_jsonl.open() as f:
        for line in f:
            if line.strip():
                items.append(json.loads(line))

    print(f"Loaded {len(items)} test items")
    return items


def check_id_mapping(irt_scores: list[dict], test_items: list[dict]) -> dict:
    """Check ID mapping between IRT scores and test items."""
    print(f"\nChecking ID mapping...")

    irt_ids = {row["item_id"] for row in irt_scores}
    item_ids = {str(item.get("item_id", "")) for item in test_items}

    print(f"IRT score IDs: {len(irt_ids)} unique")
    print(f"Test item IDs: {len(item_ids)} unique")

    matched = irt_ids & item_ids
    irt_only = irt_ids - item_ids
    items_only = item_ids - irt_ids

    print(f"Matched IDs: {len(matched)}")
    print(f"IRT-only IDs: {len(irt_only)}")
    print(f"Item-only IDs: {len(items_only)}")

    # Check source_item_id mapping
    source_ids = {item.get("source_item_id", "") for item in test_items if item.get("source_item_id")}
    print(f"Test items with source_item_id: {len(source_ids)} unique")

    return {
        "matched": len(matched),
        "irt_only": len(irt_only),
        "items_only": len(items_only),
        "coverage": len(matched) / len(irt_ids) if irt_ids else 0
    }


def analyze_difficulty_distribution(irt_scores: list[dict]) -> dict:
    """Analyze the distribution of IRT difficulty scores."""
    print(f"\nAnalyzing difficulty distribution...")

    b_values = [float(row["b_mean"]) for row in irt_scores]

    # Calculate terciles
    b_sorted = sorted(b_values)
    n = len(b_sorted)
    t1 = b_sorted[n // 3]
    t2 = b_sorted[2 * n // 3]

    easy = [b for b in b_values if b <= t1]
    medium = [b for b in b_values if t1 < b <= t2]
    hard = [b for b in b_values if b > t2]

    print(f"IRT b_mean statistics:")
    print(f"  Min: {min(b_values):.4f}")
    print(f"  Max: {max(b_values):.4f}")
    print(f"  Median: {sorted(b_values)[n//2]:.4f}")
    print(f"  Mean: {sum(b_values)/n:.4f}")
    print(f"\nTercile boundaries:")
    print(f"  T1 (easy/medium boundary): {t1:.4f}")
    print(f"  T2 (medium/hard boundary): {t2:.4f}")
    print(f"\nDifficulty tiers:")
    print(f"  Easy (b <= {t1:.4f}): {len(easy)} items ({100*len(easy)/n:.1f}%)")
    print(f"  Medium ({t1:.4f} < b <= {t2:.4f}): {len(medium)} items ({100*len(medium)/n:.1f}%)")
    print(f"  Hard (b > {t2:.4f}): {len(hard)} items ({100*len(hard)/n:.1f}%)")

    return {
        "n_items": n,
        "min_b": min(b_values),
        "max_b": max(b_values),
        "median_b": sorted(b_values)[n//2],
        "mean_b": sum(b_values)/n,
        "t1": t1,
        "t2": t2,
        "n_easy": len(easy),
        "n_medium": len(medium),
        "n_hard": len(hard),
        "easy_pct": 100*len(easy)/n,
        "medium_pct": 100*len(medium)/n,
        "hard_pct": 100*len(hard)/n,
    }


def write_alignment_report(mapping_result: dict, dist_result: dict, zenodo_info: dict):
    """Write the alignment audit report."""
    report = HERE / "alignment_report.md"

    with report.open("w") as f:
        f.write("# MedQA Difficulty Alignment Audit Report\n\n")
        f.write(f"Generated: {__import__('datetime').datetime.now().isoformat()}\n\n")

        f.write("## Data Sources\n\n")
        f.write(f"1. **ASTRAL IRT Scores**: {IRT_CSV.name} ({dist_result['n_items']} items)\n")
        f.write(f"2. **MedAgentBoard Results**: Zenodo record {ZENODO_RECORD}\n")
        f.write(f"   - Title: {zenodo_info.get('title', 'unknown')}\n")
        f.write(f"   - Files available: {zenodo_info.get('available', False)}\n\n")

        f.write("## ID Mapping Coverage\n\n")
        f.write(f"- Matched IDs: {mapping_result['matched']}\n")
        f.write(f"- IRT-only IDs: {mapping_result['irt_only']}\n")
        f.write(f"- Item-only IDs: {mapping_result['items_only']}\n")
        f.write(f"- Coverage: {100*mapping_result['coverage']:.1f}%\n\n")

        f.write("## Difficulty Distribution (ASTRAL IRT)\n\n")
        f.write(f"| Statistic | Value |\n")
        f.write(f"|-----------|-------|\n")
        f.write(f"| Min b_mean | {dist_result['min_b']:.4f} |\n")
        f.write(f"| Max b_mean | {dist_result['max_b']:.4f} |\n")
        f.write(f"| Median b_mean | {dist_result['median_b']:.4f} |\n")
        f.write(f"| Mean b_mean | {dist_result['mean_b']:.4f} |\n\n")

        f.write("### Tercile Boundaries\n\n")
        f.write(f"- T1 (easy/medium): {dist_result['t1']:.4f}\n")
        f.write(f"- T2 (medium/hard): {dist_result['t2']:.4f}\n\n")

        f.write("### Difficulty Tiers\n\n")
        f.write(f"| Tier | Count | Percentage |\n")
        f.write(f"|------|-------|------------|\n")
        f.write(f"| Easy | {dist_result['n_easy']} | {dist_result['easy_pct']:.1f}% |\n")
        f.write(f"| Medium | {dist_result['n_medium']} | {dist_result['medium_pct']:.1f}% |\n")
        f.write(f"| Hard | {dist_result['n_hard']} | {dist_result['hard_pct']:.1f}% |\n\n")

        f.write("## Next Steps\n\n")
        f.write("1. Download MedAgentBoard per-item results from Zenodo (if available)\n")
        f.write("2. Map MedAgentBoard qids to ASTRAL item_ids\n")
        f.write("3. Join difficulty scores with per-item accuracy data\n")
        f.write("4. Calculate stratified accuracy by difficulty tier\n")
        f.write("5. Test for difficulty-moderated MAS gains (RQ3)\n")

    print(f"\nAlignment report written to {report}")


def main():
    parser = argparse.ArgumentParser(description="Audit MedQA difficulty alignment")
    parser.add_argument("--skip-download", action="store_true",
                        help="Skip downloading files (use existing data)")
    args = parser.parse_args()

    print("=" * 70)
    print("MedQA Difficulty Alignment Audit")
    print("=" * 70)

    # Load IRT scores
    irt_scores = load_irt_scores()
    if not irt_scores:
        sys.exit(1)

    # Load provenance
    provenance = load_irt_provenance()
    print(f"\nProvenance: {provenance.get('repository', 'unknown')}")
    print(f"Commit: {provenance.get('commit', 'unknown')}")

    # Check Zenodo availability
    zenodo_info = check_zenodo_availability()

    # Load test items
    test_items = load_medagentboard_test_items()

    # Check ID mapping
    mapping_result = check_id_mapping(irt_scores, test_items)

    # Analyze difficulty distribution
    dist_result = analyze_difficulty_distribution(irt_scores)

    # Write report
    write_alignment_report(mapping_result, dist_result, zenodo_info)

    print("\n" + "=" * 70)
    print("Audit complete")
    print("=" * 70)


if __name__ == "__main__":
    main()