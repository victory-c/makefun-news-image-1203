# SPDX-License-Identifier: MIT
"""Local structural tests; uses only the Python standard library."""
import hashlib
import itertools
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from main import Canvas
from page import draw


def validate_png(data):
    assert data[:8] == b'\x89PNG\r\n\x1a\n'
    assert len(data) <= 1048576
    pos, types, image = 8, [], bytearray()
    while pos < len(data):
        n = struct.unpack('>I', data[pos:pos+4])[0]
        kind, payload = data[pos+4:pos+8], data[pos+8:pos+8+n]
        assert len(payload) == n
        crc = struct.unpack('>I', data[pos+8+n:pos+12+n])[0]
        assert crc == zlib.crc32(kind+payload) & 0xffffffff
        types.append(kind)
        if kind == b'IHDR':
            assert struct.unpack('>IIBBBBB', payload) == (1024,1024,8,2,0,0,0)
        if kind == b'IDAT': image.extend(payload)
        pos += n+12
    assert types == [b'IHDR', b'IDAT', b'IEND']
    assert pos == len(data)
    raw = zlib.decompress(image)
    assert len(raw) == 1024 * (1024*3+1)
    assert all(raw[y*(1024*3+1)] == 0 for y in range(1024))
    return hashlib.sha256(data).hexdigest()


class EntryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.canvas = Canvas()
        draw(cls.canvas)

    def test_text_inside_image(self):
        for label,x,y,x1,y1 in self.canvas.ink_boxes:
            self.assertTrue(28 <= x < x1 <= 994 and 9 <= y < y1 <= 1008,
                            (label,x,y,x1,y1))

    def test_text_lines_do_not_overlap(self):
        for a,b in itertools.combinations(self.canvas.ink_boxes,2):
            overlap_x = min(a[3],b[3])-max(a[1],b[1])
            overlap_y = min(a[4],b[4])-max(a[2],b[2])
            self.assertFalse(overlap_x > 1 and overlap_y > 1,(a,b))

    def test_text_avoids_illustrations(self):
        illustrations=[(427,233,606,414),(886,303,972,389),
                       (235,527,331,587),(581,538,659,595),
                       (902,510,980,568),(280,791,322,837),
                       (577,807,653,838),(933,790,999,844)]
        for a in self.canvas.ink_boxes:
            for x,y,x1,y1 in illustrations:
                overlap_x=min(a[3],x1)-max(a[1],x)
                overlap_y=min(a[4],y1)-max(a[2],y)
                self.assertFalse(overlap_x>1 and overlap_y>1,(a,(x,y,x1,y1)))

    def test_oversize_text_rejected(self):
        with self.assertRaises(ValueError):
            self.canvas.text('Too wide',0,0,20,font='bold',max_width=2)

    def test_eight_dated_stories(self):
        text = '\n'.join(b[0] for b in self.canvas.boxes)
        for marker in ['3 DECEMBER 2026','01 / UKRAINE','02 / GLOBAL CLIMATE',
                       '03 / NEPAL','04 / INDONESIA','05 / G20 DIPLOMACY',
                       '06 / CYBERSECURITY','07 / SENEGAL–EUROPE','08 / SAUDI ARABIA']:
            self.assertIn(marker,text)
        for qualifier in ['August flood toll revised','MONTHLY DATA PROVISIONAL',
                          'feared','citing Bloomberg']:
            self.assertIn(qualifier,text)

    def test_unrelated_cwd_clean_environment_determinism(self):
        digests=[]
        for seed in ('0','937'):
            with tempfile.TemporaryDirectory(prefix='news-test-') as td:
                out=Path(td)/'out'
                env={'PATH':os.environ.get('PATH','/usr/bin:/bin'),'LANG':'C.UTF-8',
                     'TZ':'UTC','PYTHONHASHSEED':seed,'MAKEFUN_OUTPUT_DIR':str(out)}
                subprocess.run([sys.executable,'-P','-s',str(ROOT/'main.py')],
                               cwd='/',env=env,check=True,timeout=20)
                self.assertEqual([p.name for p in out.iterdir()],['entry.png'])
                self.assertEqual((out/'entry.png').stat().st_mode & 0o777,0o644)
                digests.append(validate_png((out/'entry.png').read_bytes()))
        self.assertEqual(digests[0],digests[1])
        print('Deterministic PNG SHA256:',digests[0])


if __name__ == '__main__':
    unittest.main(verbosity=2)
