"""Fast, zero-dependency data-contract tests for processed CSVs and configs."""

from __future__ import annotations

import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROCESSED = ROOT / "data" / "processed"


def load_csv(name: str) -> list[dict[str, str]]:
    with (PROCESSED / name).open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


class TestDataContracts(unittest.TestCase):
    """Validates published summary artifacts and project configuration files."""

    def test_genre_dimension_and_summary_alignment(self) -> None:
        dim_genre = load_csv("dim_genre.csv")
        summary = load_csv("genre_summary.csv")
        self.assertEqual(len(dim_genre), 8)
        self.assertEqual(len(summary), 8)
        self.assertEqual(
            {r["genre_key"] for r in summary},
            {r["genre_key"] for r in dim_genre},
        )
        share_sum = sum(float(r["stream_share_pct"]) for r in summary)
        self.assertAlmostEqual(share_sum, 100.0, delta=0.05)

    def test_genre_total_tracks_equal_10000(self) -> None:
        summary = load_csv("genre_summary.csv")
        self.assertEqual(sum(int(r["track_count"]) for r in summary), 10000)

    def test_yearly_trends_span_2015_to_2025(self) -> None:
        yearly = load_csv("yearly_feature_trends.csv")
        years = [int(r["release_year"]) for r in yearly]
        self.assertEqual(years, list(range(2015, 2026)))
        self.assertEqual(sum(int(r["track_count"]) for r in yearly), 9960)

    def test_correlations_within_unit_interval(self) -> None:
        corrs = load_csv("feature_popularity_correlations.csv")
        self.assertEqual(len(corrs), 10)
        for row in corrs:
            self.assertGreaterEqual(float(row["pearson_r"]), -1.0)
            self.assertLessEqual(float(row["pearson_r"]), 1.0)
            self.assertGreaterEqual(float(row["spearman_rho"]), -1.0)
            self.assertLessEqual(float(row["spearman_rho"]), 1.0)

    def test_json_configs_are_valid(self) -> None:
        vercel = json.loads((ROOT / "vercel.json").read_text(encoding="utf-8"))
        self.assertEqual(vercel.get("outputDirectory"), "docs")

        theme = json.loads((ROOT / "powerbi" / "spotify_theme.json").read_text(encoding="utf-8"))
        self.assertIn("dataColors", theme)
        self.assertGreaterEqual(len(theme["dataColors"]), 1)
        for color in theme["dataColors"]:
            self.assertTrue(color.startswith("#") and len(color) == 7)


if __name__ == "__main__":
    unittest.main()
