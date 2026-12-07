INKSCAPE ?= inkscape -d 384 -o

SLIM = $(wildcard *.slim) $(wildcard */*.slim) $(wildcard */*/*.slim)
SVG = $(SLIM:.slim=.svg)
PNG = $(SLIM:.slim=.png)
ASE = cm_style.ase

all: $(SVG) $(PNG) $(ASE)

%.png: %.svg
	$(INKSCAPE) $@ $<

%.svg: %.slim
	slimrb $< $@

$(ASE): cm_style.slim cm_style2ase.py
	python3 cm_style2ase.py < "$<" > "$@"

clean:
	rm -f $(SVG) $(PNG) $(ASE)

.PHONY: all clean
