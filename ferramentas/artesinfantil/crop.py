import cv2,numpy as np,os
from scipy import ndimage as nd
os.makedirs('web',exist_ok=True)
def cut(im,mask,out,bd=9):
    ys,xs=np.where(mask);p=bd+4;y0,y1,x0,x1=max(0,ys.min()-p),ys.max()+p,max(0,xs.min()-p),xs.max()+p
    m=mask[y0:y1,x0:x1].astype(np.uint8);c=im[y0:y1,x0:x1].copy()
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8));m=nd.binary_fill_holes(m).astype(np.uint8)
    d=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*bd+1,2*bd+1)))
    c[m==0]=255
    a=cv2.GaussianBlur(d*255,(5,5),0);cv2.imwrite(out,np.dstack([c,a]))
def sheet(n,thr=226):
    im=cv2.imread(f'cv/{n:02d}.jpg');fg=(im.min(2)<thr).astype(np.uint8)
    fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    g=cv2.dilate(fg,np.ones((9,9),np.uint8));k,l,s,c=cv2.connectedComponentsWithStats(g)
    M=[np.zeros(fg.shape,bool) for _ in range(9)]
    for i in range(1,k):
        if s[i,4]<350: continue
        cx=s[i,0]+s[i,2]/2;cy=s[i,1]+s[i,3]/2;M[min(2,int(cy//600))*3+min(2,int(cx//600))]|=(l==i)&(fg>0)
    for j,m in enumerate(M): cut(im,m,f'web/s{n}_{j+1}.png')
if __name__=="__main__":
  for n in [15,16,17,18,19,20,21,23,24,25,31,4,5,6,2]: sheet(n)

for n in [22,26,27,33]:
    im=cv2.imread(f'cv/{n:02d}.jpg');g=(im.min(2)<200).astype(np.uint8)
    for j in range(9):
        r,c=divmod(j,3);b=g[r*600:r*600+600,c*600:c*600+600];ys=np.where(b.sum(1)>250)[0];xs=np.where(b.sum(0)>250)[0]
        cv2.imwrite(f'web/q{n}_{j+1}.jpg',im[r*600+ys[0]+2:r*600+ys[-1]-1,c*600+xs[0]+2:c*600+xs[-1]-1],[1,93])
# ovelha e exemplos grandes da amostra
for n,nm in [(16,'ovelha'),(4,'abelha'),(41,'porco'),(18,'papagaio'),(43,'folha'),(17,'camisa')]:
    im=cv2.imread(f'pg/{n:02d}.jpg');c=im[585:1345,150:935];c=cv2.resize(c,None,fx=1.3,fy=1.3,interpolation=cv2.INTER_CUBIC);m=c.min(2)<226
    k,l,s,_=cv2.connectedComponentsWithStats(cv2.dilate(m.astype(np.uint8),np.ones((9,9),np.uint8)))
    i=1+np.argmax(s[1:,4]);mm=np.zeros(m.shape,bool)
    for q in range(1,k):
        if s[q,4]>600: mm|=(l==q)&m
    cut(c,mm,f'web/{nm}.png',7)
for i in range(1,62):
    im=cv2.imread(f'pg/{i:02d}.jpg');h=im[330:1510,95:985];cv2.imwrite(f'web/p{i}.jpg',h,[1,93])
