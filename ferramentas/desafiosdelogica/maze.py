import sys; sys.path.insert(0,'/home/claude/dl')
from helper import *
import pdfplumber, collections
def solve_maze(pdf,pi,x0,y0,x1,y1,n_c=None,out='solved/maze.png'):
    p=pdfplumber.open(pdf).pages[pi]
    ls=[l for l in p.lines if l['x0']>=x0-1 and l['x1']<=x1+1 and l['top']>=y0-1 and l['bottom']<=y1+1]
    hs=[l for l in ls if abs(l['top']-l['bottom'])<0.5]; vs=[l for l in ls if abs(l['x0']-l['x1'])<0.5]
    xs=sorted(set(round(l['x0'],1) for l in vs)); c=min(b-a for a,b in zip(xs,xs[1:]) if b-a>5)
    C=round((x1-x0)/c); R=round((y1-y0)/c); cx=(x1-x0)/C; cy=(y1-y0)/R
    def hwall(r,col):  # wall on horizontal line r between columns col
        y=y0+r*cy; xm=x0+(col+.5)*cx
        return any(abs(l['top']-y)<2 and l['x0']-0.5<=xm<=l['x1']+0.5 for l in hs)
    def vwall(col,r):
        x=x0+col*cx; ym=y0+(r+.5)*cy
        return any(abs(l['x0']-x)<2 and l['top']-0.5<=ym<=l['bottom']+0.5 for l in vs)
    opens=[]
    for r in range(R):
        if not vwall(0,r): opens.append(((r,0),(r,-1)))
        if not vwall(C,r): opens.append(((r,C-1),(r,C)))
    for col in range(C):
        if not hwall(0,col): opens.append(((0,col),(-1,col)))
        if not hwall(R,col): opens.append(((R-1,col),(R,col)))
    assert len(opens)==2,opens
    (s,so),(e,eo)=opens
    prev={s:None}; q=collections.deque([s])
    while q:
        r,col=q.popleft()
        if (r,col)==e: break
        for dr,dc in [(1,0),(-1,0),(0,1),(0,-1)]:
            nr,nc=r+dr,col+dc
            if not(0<=nr<R and 0<=nc<C) or (nr,nc) in prev: continue
            if dr==1 and hwall(r+1,col): continue
            if dr==-1 and hwall(r,col): continue
            if dc==1 and vwall(col+1,r): continue
            if dc==-1 and vwall(col,r): continue
            prev[(nr,nc)]=(r,col); q.append((nr,nc))
    path=[]; k=e
    while k: path.append(k); k=prev[k]
    path=[so]+path[::-1]+[eo]
    path=path[::-1] if path[1]!=s else path
    pts=[((x0+(col+.5)*cx)*S,(y0+(r+.5)*cy)*S) for r,col in path]
    im=render(pdf,pi); d=ImageDraw.Draw(im,'RGBA')
    d.line(pts,fill=(230,40,60,235),width=int(cx*S*0.38),joint='curve')
    im.save(out); return len(path)
if __name__=="__main__":
    print(solve_maze('pdf/08.pdf',13,100,262.4,495.3,675.7))
