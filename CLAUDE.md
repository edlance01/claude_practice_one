# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Setup

Activate the local virtual environment before running any commands:

```bash
source .venv/bin/activate
python -m pip install -e .
```

## Commands

```bash
# Run the app
python -m claude_practice_one.app

# Run all tests
python -m pytest tests/

# Run a single test file
python -m pytest tests/test_app.py

# Run a single test by name
python -m pytest tests/test_app.py::test_calculate_total_success
```

## Architecture

This is a minimal `src`-layout Python package (`src/claude_practice_one/`). The package exposes a `__version__` in `__init__.py` and a `main()` entry point in `app.py`. Tests live in `tests/` and use the standard `unittest` library.
