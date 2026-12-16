INKSCAPE ?= inkscape -d 384 -o
GIMP ?= gimp

SLIM = $(wildcard *.slim) $(wildcard */*.slim) $(wildcard */*/*.slim)
SVG = $(SLIM:.slim=.svg)
PNG = $(SLIM:.slim=.png)
PNG += $(shell printf '%s\n' *.xcf */*.xcf | sed 's/ /\\ /g; s/\.xcf$$/.png/')
ASE = cm_style.ase

all: $(SVG) $(PNG) $(ASE)

%.png: %.xcf xcf2png.py
	XCF="$(CURDIR)/$<" $(GIMP) -in --batch-interpreter=python-fu-eval -b - --quit < xcf2png.py

%.png: %.svg
	$(INKSCAPE) $@ $<

%.svg: %.slim
	slimrb $< $@

$(ASE): cm_style.slim cm_style2ase.py
	python3 cm_style2ase.py < "$<" > "$@"

clean:
	rm -f $(SVG) $(PNG) $(ASE)

.PHONY: all clean
