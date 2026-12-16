# Designs

Many designs from chrissx Media and resources for those.

## Dependencies

For rebuilding all of the logos you need the following software packages:

- `make`
- `python3`
- `slimrb` (`gem install slim`)
- Inkscape (pre-1.0 versions need custom hacks)
- GIMP 3 with Python-Fu

Additionally you need our official fonts:

- [Unifont](http://www.unifoundry.com/unifont/index.html)
- Minecraft (an official source is to be determined)

## Building

To rebuild everything, run:

```sh
make clean
flags/csv2slim.py flags < flags/flags.csv
make -j$(nproc)
```

If GIMP isn't on your PATH, set `GIMP` to its executable, for example
`GIMP=/Applications/GIMP.app/Contents/MacOS/gimp` on macOS.

Running `make` might require custom configuration, like with `inkscape` < 1.0:
`INKSCAPE="inkscape -d 384 -e" make -j$(nproc)`

## Style guide

![](cm_style.svg)
