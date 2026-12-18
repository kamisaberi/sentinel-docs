# Blackbox Sentinel Sovereign SOC Treatise — Makefile
# Author: Kamran Saberifard <kamran.saberifard@stu.mehrastan.ac.ir>
# Affiliation: Department of Computer Engineering, Mehr Astan University

PDFLATEX ?= pdflatex
DOC = main

.PHONY: all clean purge view

all: $(DOC).pdf

$(DOC).pdf: $(DOC).tex
	@echo "=== Pass 1: Initial compilation ==="
	$(PDFLATEX) -interaction=nonstopmode -halt-on-error $(DOC).tex
	@echo "=== Pass 2: Cross-referencing & citations ==="
	$(PDFLATEX) -interaction=nonstopmode -halt-on-error $(DOC).tex
	@echo "=== Pass 3: Final layout & page budgeting ==="
	$(PDFLATEX) -interaction=nonstopmode -halt-on-error $(DOC).tex
	@echo "=== [PASS] $(DOC).pdf cleanly compiled ==="
	@pdfinfo $(DOC).pdf 2>/dev/null | grep -E 'Pages:|PDF version:' || true

clean:
	rm -f $(DOC).aux $(DOC).log $(DOC).out $(DOC).spl $(DOC).toc $(DOC).bbl $(DOC).blg

purge: clean
	rm -f $(DOC).pdf