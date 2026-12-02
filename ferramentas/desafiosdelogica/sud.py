import sys; sys.path.insert(0,'/home/claude/dl')
from helper import *
def solve(g):
    for r in range(9):
        for c in range(9):
            if g[r][c]==0:
                for v in range(1,10):
                    if all(g[r][k]!=v for k in range(9)) and all(g[k][c]!=v for k in range(9)) and all(g[r//3*3+a][c//3*3+b]!=v for a in range(3) for b in range(3)):
                        g[r][c]=v
                        if solve(g): return True
                        g[r][c]=0
                return False
    return True
def doit(pdf,pi,ylo,yhi,x0=272,step=32.6,out=None):
    ws=words(pdf,pi)
    cx=sorted(set(round(w['x0']) for w in ws if w['text'].isdigit() and len(w['text'])==1 and ylo<=w['top']<=yhi and w['x0']>x0-15))
    xs=[cx[0]+(cx[-1]-cx[0])/8*i for i in range(9)]
    g=[[0]*9 for _ in range(9)]
    for w in ws:
        if w['text'].isdigit() and len(w['text'])==1 and ylo<=w['top']<=yhi and w['x0']>x0-15:
            c=min(range(9),key=lambda i:abs(xs[i]-w['x0'])); r=min(range(9),key=lambda j:abs(w['top']-(ylo+4+(yhi-ylo-4-14)/8*j)))
            g[r][c]=int(w['text'])
    orig=[row[:] for row in g]; assert solve(g)
    return orig,g,xs
if __name__=="__main__":
    im=render('pdf/01.pdf',18); d=ImageDraw.Draw(im)
    for (ylo,yhi) in [(160,440),(512,786)]:
        o,g,xs=doit('pdf/01.pdf',18,ylo,yhi)
        st=(yhi-ylo-18)/8
        for r in range(9):
            for c in range(9):
                if o[r][c]==0: put(d,xs[c]+4.5,ylo+4+st*r+6,g[r][c],22)
    im.save('solved/sudoku9.png'); print(im.size)
