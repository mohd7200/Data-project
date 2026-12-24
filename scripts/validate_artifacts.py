"""Zero-dependency artifact and data-contract validator for Data-project."""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROCESSED = ROOT / "data" / "processed"
REPORTS = ROOT / "reports"

REQUIRED_FILES = [
    ROOT / "README.md",
    ROOT / "requirements.txt",
    ROOT / "vercel.json",
    ROOT / "powerbi" / "spotify_theme.json",
    PROCESSED / "dim_genre.csv",
    PROCESSED / "genre_summary.csv",
    PROCESSED / "yearly_feature_trends.csv",
    PROCESSED / "feature_popularity_correlations.csv",
    PROCESSED / "top_artists_summary.csv",
    PROCESSED / "music_analytics.db",
    REPORTS / "DATA_QUALITY_REPORT.md",
    REPORTS / "INSIGHTS_SUMMARY.md",
]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def validate() -> list[str]:
    errors: list[str] = []

    for path in REQUIRED_FILES:
        if not path.is_file():
            errors.append(f"Missing required artifact: {path.relative_to(ROOT)}")
        elif path.stat().st_size == 0:
            errors.append(f"Empty artifact: {path.relative_to(ROOT)}")

    if errors:
        return errors

    # JSON config checks
    for cfg in (ROOT / "vercel.json", ROOT / "powerbi" / "spotify_theme.json"):
        try:
            data = json.loads(cfg.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                errors.append(f"JSON root must be an object: {cfg.relative_to(ROOT)}")
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in {cfg.relative_to(ROOT)}: {exc}")

    # dim_genre vs genre_summary checks
    dim_genre = read_csv(PROCESSED / "dim_genre.csv")
    genre_summary = read_csv(PROCESSED / "genre_summary.csv")
    genre_keys = {row["genre_key"] for row in dim_genre}
    if len(dim_genre) != 8:
        errors.append(f"Expected 8 rows in dim_genre.csv, found {len(dim_genre)}")
    if len(genre_summary) != len(dim_genre):
        errors.append(f"genre_summary.csv rows ({len(genre_summary)}) != dim_genre.csv rows ({len(dim_genre)})")
    for row in genre_summary:
        if row["genre_key"] not in genre_keys:
            errors.append(f"Unknown genre_key in genre_summary.csv: {row['genre_key']}")
    share_sum = sum(float(r["stream_share_pct"]) for r in genre_summary)
    if abs(share_sum - 100.0) > 0.1:
        errors.append(f"genre_summary stream_share_pct sum {share_sum:.2f} deviates from 100%")

    # yearly_feature_trends checks (9,960 dated releases across 2015-2025)
    yearly = read_csv(PROCESSED / "yearly_feature_trends.csv")
    dated_total = sum(int(r["track_count"]) for r in yearly)
    if len(yearly) != 11:
        errors.append(f"Expected 11 yearly rows (2015-2025), found {len(yearly)}")
    if dated_total != 9960:
        errors.append(f"Expected 9,960 dated tracks in yearly_feature_trends.csv, found {dated_total}")

    # correlation bounds check
    corrs = read_csv(PROCESSED / "feature_popularity_correlations.csv")
    if len(corrs) != 10:
        errors.append(f"Expected 10 correlation rows, found {len(corrs)}")
    for row in corrs:
        for col in ("pearson_r", "spearman_rho"):
            val = float(row[col])
            if not (-1.0 <= val <= 1.0):
                errors.append(f"Out-of-range {col}={val} for feature {row['feature']}")

    return errors


def main() -> int:
    errors = validate()
    if errors:
        print("Artifact validation failed:", file=sys.stderr)
        for err in errors:
            print(f" - {err}", file=sys.stderr)
        return 1
    print("OK: All Data-project artifacts and contracts validated successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
