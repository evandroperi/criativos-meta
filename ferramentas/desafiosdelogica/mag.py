import sys; sys.path.insert(0,'/home/claude/dl')
from helper import *
import pdfplumber
p=pdfplumber.open('pdf/07.pdf').pages[17]; ws=p.extract_words()
im=render('pdf/07.pdf',17); d=ImageDraw.Draw(im,'RGBA')
sols={168:[[8,3,4],[1,5,9],[6,7,2]],521:[[5,12,7],[10,8,6],[9,4,11]]}
for t0,M in sols.items():
    for r in range(3):
        for c in range(3):
            x=96+76*c; y=t0+76.3*r
            if not any(x<w['x0']<x+76 and y<w['top']<y+76 for w in ws): put(d,x+38,y+40,M[r][c],40)
    for w in ws:
        if w['text'].isdigit() and w['x0']>395 and t0+30<w['top']<t0+80:
            cx=(w['x0']+w['x1'])/2*S; cy=(w['top']+w['bottom'])/2*S
            d.line([(cx-28,cy+28),(cx+28,cy-28)],fill=(220,30,50,220),width=7)
im.save('solved/magico.png')
