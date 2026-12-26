"""Compare pre-recorded human behavior simulation forecasts with observed outcomes."""
import argparse
import csv
import json
import sys

LABELS = ("original", "variant", "inconclusive")


def score(stream):
    rows = csv.DictReader(stream)
    if rows.fieldnames != ["id", "forecast", "observed"]:
        raise ValueError("Expected header id,forecast,observed")
    seen = set()
    matrix = {p: dict.fromkeys(LABELS, 0) for p in LABELS}
    for row in rows:
        key = row["id"].strip()
        if not key or key in seen or None in row:
            raise ValueError(f"Line {rows.line_num}: blank or duplicate ID, or extra column")
        seen.add(key)
        p, y = row["forecast"], row["observed"]
        if p not in LABELS or y not in LABELS:
            raise ValueError(f"Line {rows.line_num}: expected one of {LABELS}")
        matrix[p][y] += 1
    if not seen:
        raise ValueError("No outcomes to score")
    hits = sum(matrix[label][label] for label in LABELS)
    recommended = sum(matrix["variant"].values())
    actual = sum(matrix[p]["variant"] for p in LABELS)
    picked = matrix["variant"]["variant"]
    return {
        "experiments": len(seen),
        "matches": hits,
        "accuracy": hits / len(seen),
        "variant_recommendations": recommended,
        "confirmed_variant_wins": picked,
        "variant_precision": picked / recommended if recommended else None,
        "variant_recall": picked / actual if actual else None,
        "missed_variant_wins": actual - picked,
        "forecast_by_observed": matrix,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=argparse.FileType("r", encoding="utf-8-sig"))
    args = parser.parse_args()
    try:
        print(json.dumps(score(args.file), indent=2))
    except (ValueError, csv.Error) as exc:
        sys.exit(str(exc))
