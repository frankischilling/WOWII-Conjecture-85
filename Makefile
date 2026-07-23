.PHONY: all pdf verify clean

all: verify pdf

verify:
	python3 wowii_conjecture85_counterexample.py

pdf:
	latexmk -pdf -interaction=nonstopmode -halt-on-error conjecture85_counterexample.tex

clean:
	latexmk -C conjecture85_counterexample.tex
