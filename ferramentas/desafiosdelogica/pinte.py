import sys; sys.path.insert(0,'/home/claude/dl')
from helper import *
import pdfplumber
pdf=pdfplumber.open('pdf/11.pdf'); g=pdf.pages[18]
def pattern(xlo,xhi,ylo,yhi):
    cs=[r for r in g.rects if abs(r['width']-8)<0.3 and xlo<r['x0']<xhi and ylo<r['top']<yhi]
    x0=min(r['x0'] for r in cs); y0=min(r['top'] for r in cs)
    M=[[0]*12 for _ in range(12)]
    for r in cs:
        if r['non_stroking_color'][0]<0.5: M[round((r['top']-y0)/8)][round((r['x0']-x0)/8)]=1
    return M
def paint(pi,M,out,gx=85.0,gy=248.56,c=39.525):
    im=render('pdf/11.pdf',pi); d=ImageDraw.Draw(im,'RGBA')
    for r in range(12):
        for k in range(12):
            if M[r][k]:
                d.rectangle([(gx+k*c+2.5)*S,(gy+r*c+2.5)*S,(gx+(k+1)*c-2.5)*S,(gy+(r+1)*c-2.5)*S],fill=(30,80,210,235))
    im.save(out)
M=pattern(0,300,370,480)
for row in M: print(''.join('#' if v else '.' for v in row))
paint(14,M,'solved/pinte.png')
im=Image.open('solved/pinte.png'); d=ImageDraw.Draw(im); put(d,210,783,"dinossauro!",26); im.save('solved/pinte.png')
