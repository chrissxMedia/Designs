from os import environ
from pathlib import Path
from gi.repository import Gimp, Gio

source = Path(environ['XCF'])
mode = Gimp.RunMode.NONINTERACTIVE
image = Gimp.file_load(mode, Gio.File.new_for_path(str(source)))
if image is None:
    raise RuntimeError(f'Failed to load {source}')

export = Gimp.get_pdb().lookup_procedure('file-png-export')
config = export.create_config()
config.set_property('run-mode', mode)
config.set_property('image', image)
config.set_property('file', Gio.File.new_for_path(str(source.with_suffix('.png'))))
for prop in config.list_properties():
    if prop.name.startswith('include-') or prop.name in ('bkgd', 'offs', 'phys', 'time'):
        config.set_property(prop.name, False)

result = export.run(config)
image.delete()
if result.index(0) != Gimp.PDBStatusType.SUCCESS:
    raise RuntimeError(f'Failed to export {source}')
