ART := $(wildcard articulos/*.tex)
PDF := $(ART:.tex=.pdf)
WORD := $(patsubst articulos/%.tex,docx/%.docx,$(ART))
PLAN := $(wildcard plan/*.tex)
TEX := latexmk -pdf -interaction=nonstopmode -halt-on-error

.PHONY: all libro articulos docx plan clean
all: libro articulos docx plan
libro: libro/ElFinDeLaCiencia.pdf
articulos: $(PDF)
docx: $(WORD)
plan: $(PLAN:.tex=.pdf)

libro/ElFinDeLaCiencia.pdf: $(wildcard libro/src/*.tex)

%.pdf: %.tex
	mkdir -p build/$(@D)/src
	cd $(@D) && $(TEX) -outdir=../build/$(@D) $(<F)
	cp build/$@ $@

docx/%.docx: articulos/%.tex
	mkdir -p docx build/docx
	pandoc "$<" -o "build/$@"
	mv "build/$@" "$@"

clean:
	rm -rf build/libro build/articulos build/plan build/docx
