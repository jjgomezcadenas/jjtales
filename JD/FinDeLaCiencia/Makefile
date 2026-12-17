ART := $(wildcard articulos/*.tex)
PDF := $(ART:.tex=.pdf)
WORD := $(patsubst articulos/%.tex,docx/%.docx,$(ART))
PLAN := $(wildcard plan/*.tex)
TEX := latexmk -pdf -interaction=nonstopmode -halt-on-error

.PHONY: all libro propuesta editorial articulos docx plan clean
all: editorial articulos docx plan
editorial: propuesta libro
libro: libro/MundoFeliz.pdf
propuesta: libro/ElFinDeLaCiencia-propuesta.pdf
articulos: $(PDF)
docx: $(WORD)
plan: $(PLAN:.tex=.pdf)

libro/MundoFeliz.pdf: $(wildcard libro/src/*.tex)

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
