# Reproducibility checklist

1. Install the dependencies listed in `requirements.txt` in a virtual environment.
2. Run the tests in `tests/` with your Python test runner.
3. Review `reports/DATA_QUALITY_REPORT.md` before interpreting the results.
4. Compare the Python and SQLite results using the verification workflow in `src/verify_music_analytics.py`.
5. Check the date sentinel (`date_key = -1`) when comparing dated releases with the full catalog.

The README describes the published baseline. Recompute metrics after changing the input data rather than assuming the baseline still applies.
