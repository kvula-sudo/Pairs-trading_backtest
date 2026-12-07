ifeq ($(OS),Windows_NT)
BOOT = py
PY = .venv/Scripts/python
else
BOOT = python3
PY = .venv/bin/python
endif

.PHONY: dev test

.venv/.installed: requirements.txt
	$(BOOT) -m venv .venv
	$(PY) -m pip install -r requirements.txt
	$(PY) -c "open('.venv/.installed', 'w').close()"

dev: .venv/.installed
	$(PY) pairs_trading.py

test: .venv/.installed
	$(PY) -m unittest discover -s tests -v
