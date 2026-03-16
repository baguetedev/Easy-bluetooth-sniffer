.PHONY: all venv install

all: install
	./venv/bin/python bluetoothsniffer.py

venv:
	python3 -m venv venv

install: venv
	./venv/bin/pip install bleak
