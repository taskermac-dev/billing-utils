.PHONY: test

test:
	python -m pytest --cov=billing --cov-report=xml:coverage.xml
