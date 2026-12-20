# Makefile for Resume-as-Code

VENV := venv

# Prefer the local virtualenv when it exists (CI installs into the interpreter
# directly, so the plain commands are used there). Evaluated when a recipe runs,
# so `make install` uses the interpreter it has just created.
PYTHON = $(if $(wildcard $(VENV)/bin/python),$(VENV)/bin/python,python)
PIP = $(PYTHON) -m pip

.PHONY: help install venv dev build test clean generate lint

help:
	@echo "Resume-as-Code - Development Tasks"
	@echo ""
	@echo "Usage: make [target]"
	@echo ""
	@echo "Targets:"
	@echo "  help      Show this help message"
	@echo "  install   Install all dependencies"
	@echo "  venv      Create the local virtualenv (venv/)"
	@echo "  generate  Generate CV outputs (HTML/JSON/PDF)"
	@echo "  dev       Start development server"
	@echo "  build     Build production app"
	@echo "  test      Run tests"
	@echo "  clean     Remove generated files"
	@echo "  lint      Lint code"

venv:
	@test -d $(VENV) || python3 -m venv $(VENV)

install: venv
	$(PIP) install -r backend/requirements.txt
	$(PYTHON) -m playwright install chromium
	$(PIP) install -U pylint
	cd web && npm install

generate:
	$(PYTHON) backend/generate.py

dev:
	cd web && npm run dev

build:
	$(PYTHON) backend/generate.py
	cd web && npm run build

test:
	$(PYTHON) -m pytest tests/ -v

clean:
	rm -rf dist/
	rm -rf web/dist
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

lint:
	$(PYTHON) -m pylint backend/**/*.py
	cd web && npm run lint

.DEFAULT_GOAL := help
