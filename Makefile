PYTHON ?= python3
EXAMPLE = examples/spec_tests.json
OUTPUT = out/spec_tests.bin

.PHONY: test run clean

test:
	PYTHONPATH=src $(PYTHON) -m unittest discover -s tests -v

run:
	$(PYTHON) src/assembler.py $(EXAMPLE) $(OUTPUT) --test

clean:
	rm -rf out
