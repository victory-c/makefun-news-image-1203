# SPDX-License-Identifier: MIT
"""Original geometric illustrations, not documentary photographs."""
import math
INK='#172c35'
PAPER='#f6f1e7'
RED='#b63e32'
TEAL='#177d80'
GOLD='#d49a40'

def burst(c,x,y,r,color):
    c.polygon([(x+math.cos(i*math.pi/12)*(r if i%2==0 else r*.52),
                y+math.sin(i*math.pi/12)*(r if i%2==0 else r*.52)) for i in range(24)],color)

def kyiv(c,x,y):
    # Silhouetted civic architecture, fractured mall roof and emergency light.
    c.circle(x+95,y+85,79,'#25444d')
    for i,(dx,h,w) in enumerate([(0,39,18),(23,68,22),(50,49,20),(76,94,21),(105,61,23),(134,42,21)]):
        c.rect(x+dx,y+143-h,w,h,'#567078')
        for row in range(2,int(h/13)):
            c.rect(x+dx+5,y+143-row*12,4,5,'#adc0b8')
    c.rect(x+8,y+143,154,5,'#8ba09f')
    c.polygon([(x+22,y+115),(x+107,y+115),(x+116,y+126),(x+128,y+116),(x+169,y+118),(x+169,y+157),(x+22,y+157)],'#aab5ac')
    for dx in range(30,160,20): c.rect(x+dx,y+132,11,19,'#25444d')
    burst(c,x+121,y+99,26,GOLD)
    burst(c,x+121,y+99,15,RED)
    c.line(x+160,y+22,x+136,y+68,'#aab5ac',2)
    c.polygon([(x+160,y+21),(x+161,y+37),(x+150,y+29)],'#aab5ac')
    c.rect(x+105,y+164,45,15,PAPER)
    c.rect(x+122,y+160,10,5,RED)
    c.rect(x+122,y+167,4,10,RED)
    c.rect(x+119,y+170,10,4,RED)
    for dx in (114,142): c.circle(x+dx,y+180,4,INK)

def globe(c,x,y,r):
    c.circle(x,y,r,'#e6b57c')
    for dy in (-.5,0,.5):
        half=math.sqrt(1-dy*dy)*r
        c.line(x-half,y+r*dy,x+half,y+r*dy,'#cb9666',1)
    c.polygon([(x-r*.69,y-r*.43),(x-r*.34,y-r*.68),(x-r*.06,y-r*.47),(x-r*.15,y-r*.1),(x-r*.43,y+r*.02),(x-r*.56,y-r*.15)],'#718976')
    c.polygon([(x-r*.32,y+r*.03),(x-r*.04,y+r*.17),(x-r*.11,y+r*.5),(x-r*.31,y+r*.77),(x-r*.43,y+r*.28)],'#718976')
    c.polygon([(x+r*.2,y-r*.42),(x+r*.64,y-r*.3),(x+r*.77,y+r*.01),(x+r*.43,y+r*.13),(x+r*.32,y+r*.49),(x+r*.12,y+r*.12)],'#718976')
    c.line(x-r*.82,y+r*.05,x+r*.8,y+r*.05,RED,9)
    c.polygon([(x+r*.83,y+r*.05),(x+r*.52,y-r*.10),(x+r*.52,y+r*.2)],RED)

def mountain(c,x,y):
    c.polygon([(x,y+48),(x+35,y),(x+70,y+48)],TEAL)
    c.polygon([(x+25,y+48),(x+64,y+5),(x+96,y+48)],'#91a9a0')
    c.polygon([(x+25,y+14),(x+35,y),(x+47,y+17),(x+34,y+12)],PAPER)
    for d in (0,8): c.line(x,y+52+d,x+96,y+52+d,TEAL,2)

def dove(c,x,y):
    c.polygon([(x,y+24),(x+22,y+30),(x+14,y+2),(x+40,y+23),(x+51,y+4),(x+57,y+31),(x+75,y+32),(x+60,y+42),(x+33,y+44)],TEAL)
    c.line(x+55,y+43,x+76,y+56,TEAL,2)
    c.line(x+69,y+51,x+78,y+43,TEAL,2)

def summit(c,x,y):
    c.circle(x+38,y+27,25,'#e2c6a1')
    c.circle(x+38,y+27,15,PAPER)
    for angle in range(0,360,60):
        a=math.radians(angle)
        c.circle(x+38+34*math.cos(a),y+27+25*math.sin(a),5,TEAL)
    c.line(x+55,y+2,x+78,y+52,RED,4)

def lock(c,x,y):
    c.circle(x+21,y+16,15,TEAL)
    c.circle(x+21,y+16,9,PAPER)
    c.rect(x,y+15,42,31,TEAL)
    c.circle(x+21,y+28,4,PAPER)
    c.rect(x+19,y+28,4,9,PAPER)

def boat(c,x,y):
    c.polygon([(x,y+30),(x+76,y+30),(x+60,y+45),(x+15,y+45)],TEAL)
    for dx in (16,30,44,58):
        c.circle(x+dx,y+20,4,INK)
        c.rect(x+dx-3,y+24,6,7,INK)
    for dx in range(0,80,20): c.line(x+dx,y+50,x+dx+12,y+50,TEAL,2)

def tower(c,x,y):
    c.polygon([(x+9,y+53),(x+13,y),(x+44,y),(x+51,y+53)],TEAL)
    for dy in range(8,48,8): c.line(x+19,y+dy,x+39,y+dy,PAPER,2)
    burst(c,x+51,y+14,15,GOLD)
