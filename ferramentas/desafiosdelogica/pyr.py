import sys; sys.path.insert(0,'/home/claude/dl')
from helper import *
import pdfplumber
def fill_bricks(pdf,pi,rows_vals,ytop,ybot,img=None,size=20):
    p=pdfplumber.open(pdf).pages[pi]
    rs=[r for r in p.rects if 20<r['width']<120 and 20<r['height']<80 and ytop<=r['top']<=ybot]
    ws=[w for w in p.extract_words() if ytop<=w['top']<=ybot+60]
    tops=sorted(set(round(r['top']) for r in rs))
    im=img or render(pdf,pi); d=ImageDraw.Draw(im)
    for k,t in enumerate(tops):
        row=sorted([r for r in rs if abs(r['top']-t)<3],key=lambda r:r['x0'])
        assert len(row)==len(rows_vals[k]),(len(row),rows_vals[k])
        for r,v in zip(row,rows_vals[k]):
            has=any(r['x0']<w['x0']<r['x1'] and r['top']<w['top']<r['bottom'] for w in ws)
            if not has: put(d,(r['x0']+r['x1'])/2,(r['top']+r['bottom'])/2,v,size)
    return im
if __name__=="__main__":
    a=[[229],[119,110],[61,58,52],[30,31,27,25],[14,16,15,12,13],[7,7,9,6,6,7]]
    b=[[167],[77,90],[38,39,51],[20,18,21,30],[10,10,8,13,17],[4,6,4,4,9,8]]
    im=fill_bricks('pdf/07.pdf',15,a,150,460,size=24)
    im=fill_bricks('pdf/07.pdf',15,b,500,800,img=im,size=24)
    im.save('solved/piramide.png')
