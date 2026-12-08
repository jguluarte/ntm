
.PHONY: lint lint-markdown lint-yaml lint-python lint-editorconfig
.PHONY: lint-fix test test-names test-picker test-plugin

YAML_FILES := $(shell git ls-files -- '*.yml' '*.yaml')

lint: lint-markdown lint-yaml lint-python lint-editorconfig
	prettier --check .

lint-markdown:
	markdownlint-cli2

lint-yaml:
	yamllint --strict $(YAML_FILES)

lint-python:
	ruff check

lint-editorconfig:
	editorconfig-checker

lint-fix:
	prettier --write .
	markdownlint-cli2 --fix

test: test-names test-picker test-plugin

test-names:
	bats tests

test-picker:
	pytest

test-plugin:
	claude plugin validate .
	claude plugin validate plugin
