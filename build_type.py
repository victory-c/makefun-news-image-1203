# SPDX-License-Identifier: MIT
"""Development-only font asset builder; Pillow is NOT used by the entry."""
import base64
import json
from pathlib import Path
import zlib
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
FONTS = {
    'sans': 'DejaVuSans.ttf',
    'bold': 'DejaVuSans-Bold.ttf',
    'serif': 'DejaVuSerif-Bold.ttf',
}
SIZES = {
    'sans': [12, 13, 14, 15, 16, 18],
    'bold': [12, 13, 14, 15, 20, 24, 26, 32, 36],
    'serif': [22, 24, 28, 40, 60],
}
CHARS = ''.join(chr(i) for i in range(32, 127)) + 'éñ°–’·'

def build():
    atlas = {}
    for name, filename in FONTS.items():
        for size in SIZES[name]:
            font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/' + filename, size * 2)
            glyphs = {}
            for char in CHARS:
                box = font.getbbox(char, anchor='lt')
                width, height = max(1, int(box[2])), max(1, int(box[3]))
                im = Image.new('L', (width, height))
                ImageDraw.Draw(im).text((0, 0), char, font=font, fill=255, anchor='lt')
                # Preserve baseline positioning separately from the cropped ink.
                top = font.getbbox(char)[1]
                glyphs[char] = [round(font.getlength(char), 3), width, height, top,
                                base64.b64encode(im.tobytes()).decode()]
            atlas[f'{name}:{size}'] = glyphs
    data = zlib.compress(json.dumps(atlas, separators=(',', ':')).encode(), 9)
    (ROOT / 'type.atlas').write_bytes(data)
    print('Built font coverage data:', len(data), 'bytes')

if __name__ == '__main__':
    build()
