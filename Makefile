.PHONY: validate test-contracts test pipeline verify charts dashboard

validate:
	python scripts/validate_artifacts.py

test-contracts:
	python -m unittest tests/test_data_contracts.py -v

test:
	python -m unittest discover -s tests -v

pipeline:
	python -m src.music_pipeline

verify:
	python -m src.verify_music_analytics

charts:
	python -m src.generate_charts

dashboard:
	python -m http.server --directory docs 8080
