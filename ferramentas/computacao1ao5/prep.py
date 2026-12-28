import cv2,numpy as np,glob,os
os.makedirs('pg',exist_ok=True);os.makedirs('fg',exist_ok=True)
bx=set()
for i in range(3,68):
    m=cv2.imread(f'am/{i:02d}.jpg');w=(m.min(axis=2)>250).astype(np.uint8)
    row=w[:, 100:980].mean(axis=1);col=w[300:1450].mean(axis=0)
    # papel branco: maior bloco
    c=np.where(col>.35)[0];r=np.where(row[250:]>.35)[0]+250
    b=(c[0],r[0],c[-1]+1,r[-1]+1);bx.add(b);cv2.imwrite(f'pg/{i:02d}.jpg',m[b[1]:b[3],b[0]:b[2]],[1,95])
print(bx)
# figuras: componentes por página
def cutc(img):
    g=img.min(axis=2);ink=(g<235).astype(np.uint8)
    k=cv2.dilate(ink,np.ones((31,31),np.uint8));n,l,s,_=cv2.connectedComponentsWithStats(k)
    return [s[j] for j in range(1,n) if s[j][4]>14000]
for p in range(2,22):
    im=cv2.imread(f'cv/{p:02d}.png',cv2.IMREAD_UNCHANGED)
    if im.shape[2]==4:
        a=im[:,:,3:]/255.;im=(im[:,:,:3]*a+255*(1-a)).astype(np.uint8)
    col=p in(6,17,18,19,20,21)
    H=2160
    # fundo = flood a partir da borda
    f=im.copy();mk=np.zeros((H+2,H+2),np.uint8)
    for pt in[(0,0),(H-1,0),(0,H-1),(H-1,H-1),(H//2,0),(H//2,H-1),(0,H//2),(H-1,H//2)]:cv2.floodFill(f,mk,pt,(255,0,255),(12,)*3,(12,)*3,cv2.FLOODFILL_FIXED_RANGE)
    bg=(f==(255,0,255)).all(axis=2)
    al=np.where(bg,0,255).astype(np.uint8)
    al=cv2.erode(al,np.ones((3,3),np.uint8));al=cv2.GaussianBlur(al,(3,3),0)
    rg=np.dstack([im,al])
    if col:
        ys,xs=np.where(al>0);cv2.imwrite(f'fg/{p:02d}.png',rg[ys.min():ys.max()+1,xs.min():xs.max()+1]);continue
    g=2 if p==4 else 3;S=H//g
    lab={}
    ink=(im.min(axis=2)<200).astype(np.uint8);n,l,s,c=cv2.connectedComponentsWithStats(cv2.dilate(ink,np.ones((9,9),np.uint8)))
    for j in range(1,n):
        cx,cy=c[j];lab.setdefault((min(int(cy//S),g-1),min(int(cx//S),g-1)),[]).append(j)
    for(r,q),js in lab.items():
        m=np.isin(l,js);ys,xs=np.where(m);y0,y1,x0,x1=max(ys.min()-3,0),ys.max()+4,max(xs.min()-3,0),xs.max()+4
        sub=rg[y0:y1,x0:x1].copy()
        # tira pedaços de vizinhos
        ot=(l[y0:y1,x0:x1]>0)&~m[y0:y1,x0:x1];sub[ot,3]=0
        cv2.imwrite(f'fg/{p:02d}_{r*g+q+1}.png',sub)
