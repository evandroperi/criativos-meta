import sys; sys.path.insert(0,'/home/claude/dl')
from helper import *
import pdfplumber
p=pdfplumber.open('pdf/10.pdf').pages[10]; ws=p.extract_words()
A="""13 14 15 16 17 18 19
12 39 38 37 36 35 20
11 40 43 44 45 34 21
10 41 42 49 46 33 22
9 8 7 48 47 32 23
4 5 6 29 30 31 24
3 2 1 28 27 26 25"""
B="""3 2 25 24 23 22 21
4 1 26 27 28 29 20
5 48 47 44 43 30 19
6 49 46 45 42 31 18
7 38 39 40 41 32 17
8 37 36 35 34 33 16
9 10 11 12 13 14 15"""
im=render('pdf/10.pdf',10); d=ImageDraw.Draw(im,'RGBA')
for size,M in [(40.3,A),(39.2,B)]:
    rs=[r for r in p.rects if abs(r['width']-size)<0.3]
    x0=min(r['x0'] for r in rs); y0=min(r['top'] for r in rs); c=rs[0]['width']
    M=[list(map(int,l.split())) for l in M.splitlines()]
    pos={M[r][k]:(x0+(k+.5)*c,y0+(r+.5)*c) for r in range(7) for k in range(7)}
    d.line([(pos[n][0]*S,pos[n][1]*S) for n in range(1,50)],fill=(255,170,0,110),width=int(c*S*0.22),joint='curve')
    for r in range(7):
        for k in range(7):
            x=x0+k*c; y=y0+r*c
            if not any(x<w['x0']<x+c and y<w['top']<y+c for w in ws): put(d,x+c/2,y+c/2+2,M[r][k],21)
im.save('solved/caminho.png')
