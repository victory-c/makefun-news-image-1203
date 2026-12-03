# SPDX-License-Identifier: MIT
"""A deterministic, dependency-free 2x supersampled editorial rasterizer."""
import base64
import json
import math
import os
from pathlib import Path
import struct
import sys
import zlib

sys.path.insert(0, str(Path(__file__).resolve().parent))
SIZE = 1024
S = 2
W = SIZE * S
INK = '#172c35'
PAPER = '#f6f1e7'
RED = '#b63e32'
TEAL = '#177d80'
GOLD = '#d49a40'

def rgb(c):
    return tuple(bytes.fromhex(c.removeprefix('#'))) if isinstance(c, str) else c

class Canvas:
    def __init__(self):
        self.pixels = bytearray(bytes(rgb(PAPER)) * (W * W))
        self.atlas = json.loads(zlib.decompress(Path(__file__).with_name('type.atlas').read_bytes()))
        self.cache = {}
        self.boxes = []
        self.ink_boxes = []

    def rect(self, x, y, w, h, c):
        x0, y0 = max(0, round(x*S)), max(0, round(y*S))
        x1, y1 = min(W, round((x+w)*S)), min(W, round((y+h)*S))
        if x1 <= x0 or y1 <= y0: return
        row = bytes(rgb(c)) * (x1-x0)
        for yy in range(y0, y1):
            self.pixels[(yy*W+x0)*3:(yy*W+x1)*3] = row

    def polygon(self, pts, c):
        pts = [(x*S, y*S) for x,y in pts]
        color = bytes(rgb(c))
        for yy in range(max(0, math.floor(min(y for x,y in pts))), min(W, math.ceil(max(y for x,y in pts)))):
            crosses = []
            for a,b in zip(pts, pts[1:]+pts[:1]):
                if min(a[1],b[1]) <= yy+.5 < max(a[1],b[1]):
                    crosses.append(a[0]+(yy+.5-a[1])*(b[0]-a[0])/(b[1]-a[1]))
            crosses.sort()
            for x0,x1 in zip(crosses[::2],crosses[1::2]):
                left, right = max(0,math.ceil(x0-.5)), min(W,math.ceil(x1-.5))
                if right>left: self.pixels[(yy*W+left)*3:(yy*W+right)*3] = color*(right-left)

    def line(self, x0, y0, x1, y1, c, width=1):
        dx,dy=x1-x0,y1-y0
        length=math.hypot(dx,dy)
        if not length: return
        nx,ny=-dy/length*width/2,dx/length*width/2
        self.polygon([(x0+nx,y0+ny),(x1+nx,y1+ny),(x1-nx,y1-ny),(x0-nx,y0-ny)],c)

    def circle(self,x,y,r,c):
        self.polygon([(x+r*math.cos(i*math.tau/80),y+r*math.sin(i*math.tau/80)) for i in range(80)],c)

    def measure(self,text,size=16,font='sans'):
        glyphs=self.atlas[f'{font}:{size}']
        return sum(glyphs[ch][0] for ch in text)/S

    def text(self,text,x,y,size=16,font='sans',c=INK,max_width=None):
        width=self.measure(text,size,font)
        if max_width is not None and width>max_width+.5:
            raise ValueError(f'Text overflow: {text!r}, {width:.1f} > {max_width}')
        self.boxes.append([text,round(x,2),round(y,2),round(width,2),size])
        cr,cg,cb=rgb(c)
        glyphs=self.atlas[f'{font}:{size}']
        nonspace=[glyphs[ch] for ch in text if not ch.isspace()]
        if nonspace:
            top=min(g[3] for g in nonspace)/S
            bottom=max(g[3]+g[2] for g in nonspace)/S
            self.ink_boxes.append((text,x,y+top,x+width,y+bottom))
        pen=x*S
        for ch in text:
            key=(font,size,ch)
            if key not in self.cache:
                g=self.atlas[f'{font}:{size}'][ch]
                self.cache[key]=(*g[:4],base64.b64decode(g[4]))
            advance,gw,gh,top,mask=self.cache[key]
            left,up=round(pen),round(y*S+top)
            for yy in range(gh):
                py=up+yy
                if not 0<=py<W: continue
                for xx in range(gw):
                    a=mask[yy*gw+xx]
                    px=left+xx
                    if not a or not 0<=px<W: continue
                    k=(py*W+px)*3
                    if a==255: self.pixels[k:k+3]=bytes((cr,cg,cb))
                    else:
                        self.pixels[k]=(cr*a+self.pixels[k]*(255-a)+127)//255
                        self.pixels[k+1]=(cg*a+self.pixels[k+1]*(255-a)+127)//255
                        self.pixels[k+2]=(cb*a+self.pixels[k+2]*(255-a)+127)//255
            pen+=advance
        return width

    def paragraph(self,text,x,y,width,size=16,font='sans',c=INK,leading=None):
        leading=leading or size*1.4
        line=''
        for word in text.split():
            candidate=(line+' '+word).strip()
            if line and self.measure(candidate,size,font)>width:
                self.text(line,x,y,size,font,c,max_width=width)
                y+=leading; line=word
            else: line=candidate
        if line: self.text(line,x,y,size,font,c,max_width=width)
        return y+leading

    def save(self,path):
        raw=bytearray()
        p=self.pixels
        for y in range(SIZE):
            raw.append(0)
            a=y*S*W*3
            for x in range(SIZE):
                k=a+x*S*3
                for ch in range(3): raw.append((p[k+ch]+p[k+3+ch]+p[k+W*3+ch]+p[k+W*3+3+ch]+2)//4)
        def chunk(kind,data):
            return struct.pack('>I',len(data))+kind+data+struct.pack('>I',zlib.crc32(kind+data)&0xffffffff)
        data=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',SIZE,SIZE,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(raw,9))+chunk(b'IEND',b'')
        if len(data)>1048576: raise ValueError('PNG exceeds competition byte limit')
        path.write_bytes(data)
        path.chmod(0o644)

if __name__=='__main__':
    from page import draw
    canvas=Canvas()
    draw(canvas)
    output=Path(os.environ.get('MAKEFUN_OUTPUT_DIR','/output'))
    output.mkdir(parents=True,exist_ok=True,mode=0o755)
    canvas.save(output/'entry.png')
