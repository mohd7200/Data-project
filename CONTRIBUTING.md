# Contributing

Thanks for contributing to **Music Streaming Trends Analysis (Project 23)**!

## Local Setup
```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Checks Before Opening a Pull Request
1. Run the zero-dependency artifact validator:
   ```bash
   python scripts/validate_artifacts.py
   ```
2. Run the fast data-contract test suite:
   ```bash
   python -m unittest tests/test_data_contracts.py -v
   ```
3. Run the full pipeline & SQLite parity test suite (requires `requirements.txt`):
   ```bash
   python -m unittest discover -s tests -v
   ```

## Data Hygiene Guidelines
- Keep `docs/DATA_DICTIONARY.md` and `docs/STAR_SCHEMA.md` aligned when adding or renaming columns.
- Never silently drop rows with missing or malformed dates; map them to sentinel `date_key = -1` and document them in `reports/`.
- Re-run `src/verify_music_analytics.py` whenever processed metrics change.
