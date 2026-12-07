#!/usr/bin/env python3
import re
from struct import pack
from sys import stdin, stdout

lines = stdin.buffer.read().decode('utf-8').splitlines()
text_line = re.compile(r'\s*text((?:\s+[\w-]+="[^"]*")*)\s+(\S.*)')
labels = [text_line.fullmatch(line) for line in lines]
blocks = []

# shortcut: expects adjacent inline Slim text labels with quoted attributes, update if the guide changes syntax.
for name_label, hex_label in zip(labels, labels[1:]):
    if not hex_label or not hex_label[2].startswith('(#'):
        continue
    displayed_hex = hex_label[2].strip()
    match = re.fullmatch(r'\((#[0-9A-Fa-f]{6})\)', displayed_hex)
    if not match or not name_label:
        raise SystemExit(f'Invalid Slim swatch: {displayed_hex!r}')
    name = name_label[2].strip()
    hex_code = match[1].upper()
    for label in (name_label, hex_label):
        fill = re.search(r'\sfill="([^"]*)"', label[1])
        if not fill or fill[1].upper() != hex_code:
            raise SystemExit(f'{name}: Slim fill does not match {hex_code}')

    encoded_name = (name + '\0').encode('utf-16-be')
    rgb = bytes.fromhex(hex_code[1:])
    block = pack('>H', len(encoded_name) // 2) + encoded_name
    block += pack('>4s3fH', b'RGB ', *(channel / 255 for channel in rgb), 2)
    blocks.append(pack('>HI', 1, len(block)) + block)

if not blocks:
    raise SystemExit('No swatches found')

header = pack('>4sHHI', b'ASEF', 1, 0, len(blocks))
stdout.buffer.write(header + b''.join(blocks))
