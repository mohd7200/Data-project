# Project Architecture

End-to-end data flow from raw Spotify-style track ingestion through Star Schema modeling, SQL parity verification, automated checks, and interactive dashboards.

```mermaid
flowchart LR
    RAW["data/raw/spotify_tracks_raw.csv (10,095 rows)"] --> ETL["src/music_pipeline.py"]
    ETL --> QUAR["reports/quarantined_raw_rows.csv (50 rows)"]
    ETL --> DEDUP["reports/deduplication_audit.csv (45 rows)"]
    ETL --> STAR["data/processed/ (fact_tracks + 3 dims)"]
    ETL --> DB["data/processed/music_analytics.db (SQLite)"]
    STAR --> VERIFY["src/verify_music_analytics.py"]
    DB --> VERIFY
    STAR --> CHARTS["src/generate_charts.py (PNG figures)"]
    STAR --> DASH["src/build_dashboard.py (docs/index.html)"]
    STAR --> ST["streamlit_app.py"]
    STAR --> PBI["powerbi/ (DAX + Power Query M + Theme)"]
    STAR --> CHECK["scripts/validate_artifacts.py + tests/test_data_contracts.py"]
```

## Key Components

- **`src/generate_data.py`**: Deterministic synthetic dataset generator injecting realistic edge cases (duplicates, outliers, partial/missing dates).
- **`src/music_pipeline.py`**: Parses release dates, quarantines invalid records, resolves exact and logical duplicates, builds the Kimball Star Schema, computes summaries/correlations, and loads SQLite with parity checks.
- **`src/verify_music_analytics.py`**: Pure-Python scalar reconciliation confirming Top 10 artists and core Pearson correlations match SQLite and pandas.
- **`sql/oracle/` & `sql/sqlite/`**: Parallel analytical DDL, staging load, window-function rankings (`RANK`, `DENSE_RANK`, `LAG`), and reporting views.
- **`scripts/validate_artifacts.py` & `tests/test_data_contracts.py`**: Zero-dependency artifact and data-contract verification run on every push/PR in GitHub Actions (`.github/workflows/ci.yml`).
- **Presentation layers**: Static Plotly app (`docs/index.html`), Streamlit dashboard (`streamlit_app.py`), Power BI build kit (`powerbi/`), and reproducible notebook (`notebooks/music_streaming_analysis.ipynb`).
