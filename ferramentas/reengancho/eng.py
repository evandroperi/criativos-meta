import cv2,numpy as np,wave,subprocess,math,sys,os
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1080,1920,30
R='/home/claude/rg/'
LIL='/home/claude/fonts/LilitaOne-Regular.ttf'
YEL=(255,214,10)
def font(s): return ImageFont.truetype(LIL,s)
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def rgb(im): return cv2.cvtColor(np.array(im.convert('RGB')),cv2.COLOR_RGB2BGR)
def sprite(im):  # RGBA PIL -> (bgr float premul, alpha)
    a=np.array(im.convert('RGBA')); al=a[...,3:].astype(np.uint16)
    pm=(a[...,2::-1].astype(np.uint16)*al//255).astype(np.uint8)
    return pm,a[...,3]
def paste(fr,sp,x,y,op=1.0):
    pm,al=sp; h,w=al.shape; x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return
    p=pm[y0-y:y1-y,x0-x:x1-x]; a=al[y0-y:y1-y,x0-x:x1-x]
    if op<1: p=cv2.convertScaleAbs(p,alpha=op); a=cv2.convertScaleAbs(a,alpha=op)
    roi=fr[y0:y1,x0:x1]; inv=cv2.merge([255-a]*3)
    fr[y0:y1,x0:x1]=cv2.add(cv2.multiply(roi,inv,scale=1/255),p)
def rs(sp,s):
    if abs(s-1)<.004: return sp
    h,w=sp[1].shape; d=(max(1,int(w*s)),max(1,int(h*s))); return cv2.resize(sp[0],d,interpolation=cv2.INTER_LINEAR),cv2.resize(sp[1],d,interpolation=cv2.INTER_LINEAR)
def pastec(fr,sp,cx,cy,s=1,op=1): 
    sp=rs(sp,s); h,w=sp[1].shape; paste(fr,sp,int(cx-w/2),int(cy-h/2),op)

# legendas: "texto *destaque*"
def caption(txt,size=98,maxw=810):
    import re; txt=re.sub(r'(\w)\*([?”.!]+)',r'\1\2*',txt)
    toks=[];hl=False
    for part in txt.split('*'):
        for w in part.split(): toks.append((w,hl))
        hl=not hl
    while True:
        f=font(size); sp=f.getlength(' '); lines=[[]];lw=0
        for w,h in toks:
            l=f.getlength(w)
            if lines[-1] and lw+sp+l>maxw: lines.append([]);lw=0
            lw+=(sp if lines[-1] else 0)+l; lines[-1].append((w,h,l))
        if (len(lines)<=3 and all(x[2]<=maxw for L in lines for x in L)): break
        size-=6
    lh=int(size*1.12); im=Image.new('RGBA',(W,lh*len(lines)+60),(0,0,0,0)); d=ImageDraw.Draw(im)
    for i,L in enumerate(lines):
        x=(W-sum(l for *_,l in L)-sp*(len(L)-1))/2
        for w,h,l in L:
            d.text((x+4,22+i*lh+7),w,font=f,fill=(0,0,0,150),stroke_width=13,stroke_fill=(0,0,0,150)); x+=l+sp
        x=(W-sum(l for *_,l in L)-sp*(len(L)-1))/2
        for w,h,l in L:
            d.text((x,22+i*lh),w,font=f,fill=YEL if h else (255,255,255),stroke_width=12,stroke_fill=(24,16,40)); x+=l+sp
    return sprite(im)
def hookcard(txt):
    f=font(66); d0=ImageDraw.Draw(Image.new('L',(9,9))); ws=txt.split(); L=['']
    for w in ws:
        t=(L[-1]+' '+w).strip()
        if f.getlength(t)>700: L.append(w)
        else: L[-1]=t
    tw=int(max(f.getlength(t) for t in L)); h=78*len(L)+44
    im=Image.new('RGBA',(tw+100,h+16),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((8,12,tw+92,h+12),30,fill=(0,0,0,110)); d.rounded_rectangle((4,4,tw+88,h+4),30,fill=(255,255,255,255))
    for i,t in enumerate(L): d.text(((tw+92-f.getlength(t))/2,22+i*78),t,font=f,fill=(36,20,60))
    return sprite(im)
def logo():
    l=Image.open('/home/claude/brand/logo.png').convert('RGBA'); l=l.crop(l.getbbox()); l.thumbnail((150,120)); S=186
    im=Image.new('RGBA',(S*3,S*3),(0,0,0,0)); d=ImageDraw.Draw(im); d.ellipse((6,14,S*3-6,S*3-2),fill=(0,0,0,70)); d.ellipse((6,0,S*3-6,S*3-12),fill=(110,20,190,255)); d.ellipse((20,14,S*3-20,S*3-26),fill=(255,255,255,255)); im=im.resize((S,S),Image.LANCZOS)
    im.alpha_composite(l,((S-l.width)//2,(S-l.height)//2-2)); return sprite(im)
LOGO=logo()
yy,xx=np.mgrid[0:H//4,0:W//4].astype(np.float32)
def bigf(a): return cv2.resize(a,(W,H),interpolation=cv2.INTER_LINEAR)
vig=np.clip(1-0.30*(((xx/(W/4)-.5)*1.5)**2+((yy/(H/4)-.5)*1.35)**2)*1.6,0.3,1)
VIG=cv2.merge([(bigf(vig.astype(np.float32))*255).astype(np.uint8)]*3)
BASE=np.mgrid[0:H,0:W].astype(np.float32)
rng=np.random.default_rng(7)
DUST=[(rng.uniform(0,W),rng.uniform(0,H),rng.uniform(4,15),rng.uniform(-18,18),rng.uniform(-40,-12),rng.uniform(0,6)) for _ in range(26)]
_ds={}
def dot(r,c,op):
    k=(r,c,op)
    if k not in _ds:
        n=int(r*3)*2+1; g=np.mgrid[0:n,0:n]-n//2; m=np.clip(1.25-np.hypot(*g)/(r*1.15),0,1)**1.3*op
        _ds[k]=np.stack([m*c[2],m*c[1],m*c[0]],-1).astype(np.uint8)
    return _ds[k]
def addspr(fr,s,cx,cy):
    h,w=s.shape[:2];x=int(cx-w/2);y=int(cy-h/2);x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+w),min(H,y+h)
    if x1>x0 and y1>y0: fr[y0:y1,x0:x1]=cv2.add(fr[y0:y1,x0:x1],s[y0-y:y1-y,x0-x:x1-x])
def dust(fr,t):
    for x,y,r,vx,vy,p in DUST:
        addspr(fr,dot(int(r),(255,225,170),round(.18+.12*math.sin(p),2)),(x+vx*t+14*math.sin(t+p))%W,(y+vy*t)%H)
IM={}
def scene_img(name):
    if name not in IM: IM[name]=cv2.imread(R+f'img/{name}.jpg')
    return IM[name]
def draw_img(v,u,t,T):
    """v: nome, z0,z1 zoom; fx,fy foco (0-1); depth: (cx,cy,rx,ry) do personagem para o movimento 3D"""
    im=scene_img(v['n']); ih,iw=im.shape[:2]
    e=u*u*(3-2*u)*.6+u*.4; z=v.get('z0',1.04)+(v.get('z1',1.16)-v.get('z0',1.04))*e
    z*=1+.05*(1-ease(t/.35))
    fx=v.get('fx',.5)+(v.get('fx1',v.get('fx',.5))-v.get('fx',.5))*e; fy=v.get('fy',.42)+(v.get('fy1',v.get('fy',.42))-v.get('fy',.42))*e
    cw=iw/z; ch=cw*H/W; x0=min(max(fx*iw-cw/2,0),iw-cw); y0=min(max(fy*ih-ch/2,0),max(0,ih-ch))
    sx=cw/W; mx=BASE[1]*sx+x0; my=BASE[0]*sx+y0
    cx,cy,rx,ry=v.get('d',(.5,.5,.3,.3)); T0=v.get('t0',0)+t
    gx=((np.mgrid[0:H//8,0:W//8][1]*8*sx+x0)/iw-cx)/rx; gy=((np.mgrid[0:H//8,0:W//8][0]*8*sx+y0)/ih-cy)/ry
    g=np.exp(-(gx*gx+gy*gy)).astype(np.float32); g=cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR)
    a=v.get('amp',26); ox=math.sin(T0*1.15)*a; oy=math.sin(T0*1.9+.7)*a*.33
    mx=mx-g*ox+(1-g)*ox*.35; my=my-g*oy
    np.clip(mx,0,iw-1.01,out=mx); np.clip(my,0,ih-1.01,out=my)
    fr=cv2.remap(im,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR)
    fr=cv2.multiply(fr,VIG,scale=1/255); dust(fr,T); return fr
PG={}
def page(k,n):
    if (k,n) not in PG:
        im=Image.open(R+f'am/{k}/{n}.jpg').convert('RGB'); b=(92,240,988,1514) if k=='i69' else (87,226,993,1512) if k!='i15' else (92,212,988,1514)
        if n=='64' and k=='i15': b=(40,225,1040,960)
        p=im.crop(b); w=980; p=p.resize((w,int(p.height*w/p.width)),Image.LANCZOS)
        s=Image.new('RGBA',(w+60,p.height+60),(0,0,0,0)); sh=Image.new('L',s.size,0); ImageDraw.Draw(sh).rounded_rectangle((26,34,w+36,p.height+44),14,fill=150)
        s.putalpha(Image.fromarray(cv2.GaussianBlur(np.array(sh),(0,0),12))); s.paste(p,(30,30)); 
        PG[(k,n)]=sprite(s)
    return PG[(k,n)]
BG={}
def bg(name,col):
    if (name,col) not in BG:
        im=cv2.resize(scene_img(name),(W,H)); s=cv2.resize(im,(135,240)); s=cv2.GaussianBlur(s,(0,0),7); s=cv2.resize(s,(W,H),interpolation=cv2.INTER_CUBIC)
        c=np.full_like(s,col[::-1]); BG[(name,col)]=cv2.addWeighted(s,.45,c,.5,0)
    return BG[(name,col)]
def draw_pages(v,u,t,T,col):
    fr=bg(v['bg'],col).copy(); dust(fr,T); ps=v['p']; q=len(ps); d=v['_d']; seg=d/q
    i=min(q-1,int(t/seg)); tt=t-i*seg
    for j in (i-1,i):
        if j<0: continue
        p=ps[j]; k,n=p[0],p[1]; z=p[2] if len(p)>2 else 1.0; fx,fy=(p[3],p[4]) if len(p)>4 else (.5,.33)
        if j==i-1 and tt>.3: continue
        uu=min(1,(tt if j==i else seg)/seg); zz=(z*(1+.05*uu))*(.93 if z<1.05 else 1)
        e=ease((tt)/.32) if j==i else 1
        sp=page(k,n); M=zz; hh,ww=sp[1].shape
        ax=W/2-(fx*ww)*M; ay=(700 if z>1.05 else 700)-(fy*hh)*M; rot=(1-e)*7
        A=cv2.getRotationMatrix2D((0,0),rot,M); A[0,2]=ax+(1-e)*900; A[1,2]=ay+(1-e)*120
        pm=cv2.warpAffine(sp[0],A,(W,H),flags=cv2.INTER_AREA if M<1 else cv2.INTER_LINEAR); al=cv2.warpAffine(sp[1],A,(W,H),flags=cv2.INTER_LINEAR)
        fr=cv2.add(cv2.multiply(fr,cv2.merge([255-al]*3),scale=1/255),pm)
    return fr
def numcard(a,b,col):
    f=font(330 if len(a)<=3 else 150 if len(a)<8 else 118); im=Image.new('RGBA',(980,620),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((52,42,948,602),60,fill=(0,0,0,110)); d.rounded_rectangle((40,24,940,584),60,fill=YEL+(255,)); 
    L=a.split('|'); y=92 if len(L)==1 and len(a)<=3 else 90
    for t in L: d.text((490,y),t,font=f,fill=(36,20,60),anchor='mt'); y+=f.size*1.02
    fb=font(82)
    for t in b.split('|'): d.text((490,max(y+26,430)),t,font=fb,fill=col,anchor='mt'); y=max(y+26,370)+68
    return sprite(im)
def draw_num(v,u,t,T,col):
    fr=bg(v['bg'],col).copy(); dust(fr,T)
    ps=v['p']
    for j,(k,n) in enumerate(ps):
        e=ease((t-j*.07)/.35); 
        if e<=0: continue
        a=(j-(len(ps)-1)/2); sp=page(k,n); hh,ww=sp[1].shape; M=.58; A=cv2.getRotationMatrix2D((ww/2,hh*1.25),-a*9*e-math.sin(T*.8)*1.2,M); A[0,2]+=W/2-ww/2; A[1,2]+=640-hh/2-40+(1-e)*900
        pm=cv2.warpAffine(sp[0],A,(W,H),flags=cv2.INTER_AREA); al=cv2.warpAffine(sp[1],A,(W,H)); fr=cv2.add(cv2.multiply(fr,cv2.merge([255-al]*3),scale=1/255),pm)
    if '_nc' not in v: v['_nc']=numcard(v['a'],v['b'],v.get('c',(120,30,190)))
    s=min(1,t/.16); s=.5+.62*ease(s) if t<.16 else 1.12-.12*ease((t-.16)/.2)
    pastec(fr,v['_nc'],W/2,v.get('y',760),s*.86); return fr
def draw_end(v,u,t,T,col):
    if '_c' not in v:
        c=Image.open(R+'cov/'+v['cov']).convert('RGBA'); c.thumbnail((800,800),Image.LANCZOS); bb=Image.new('RGBA',(c.width+60,c.height+60),(0,0,0,0)); m=Image.new('L',c.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,c.width-1,c.height-1),44,fill=255)
        ImageDraw.Draw(bb).rounded_rectangle((30,42,c.width+34,c.height+50),44,fill=(0,0,0,120)); bb.paste(c,(26,26),m); v['_c']=sprite(bb)
        f=font(74); w=int(f.getlength('Toque em ver detalhes'))+120; b=Image.new('RGBA',(w+20,160),(0,0,0,0)); d=ImageDraw.Draw(b); d.rounded_rectangle((8,16,w+8,150),66,fill=(0,0,0,110)); d.rounded_rectangle((4,4,w+4,138),66,fill=(30,180,90)); d.text(((w+8)/2,72),'Toque em ver detalhes',font=f,fill='white',anchor='mm'); v['_b']=sprite(b)
        v['_t']=caption(v['t'],84,v.get('tw',780))
    fr=bg(v['bg'],col).copy()
    for i in range(12):
        a=i*math.pi/6+T*.12; x=W/2+math.cos(a)*1600; y=700+math.sin(a)*1600; a2=a+.16; ov=np.array([[W/2,700],[x,y],[W/2+math.cos(a2)*1600,700+math.sin(a2)*1600]],np.int32); m=np.zeros_like(fr); cv2.fillPoly(m,[ov],(26,26,26)); fr=cv2.add(fr,m)
    dust(fr,T); e=ease(t/.3); pastec(fr,v['_c'],W/2,650+10*math.sin(T*2),(.6+.4*e))
    pastec(fr,v['_t'],W/2,1150,1,ease((t-.15)/.2) if t>.15 else 0.01)
    if t>v['bt']: tb=t-v['bt']; pastec(fr,v['_b'],W/2,1330,(.7+.3*ease(tb/.2))*(1+.035*math.sin(tb*7)))
    return fr
BK=[(rng.uniform(0,W),rng.uniform(0,H),int(rng.uniform(40,130)),rng.uniform(-30,30),rng.uniform(-25,25),round(rng.uniform(.16,.42),2)) for _ in range(15)]
def freeze(fr0,t):
    if t<2.5/30: return cv2.addWeighted(fr0,.35,np.full_like(fr0,255),.65,0)
    z=1+.02*t; g=cv2.cvtColor(fr0,cv2.COLOR_BGR2GRAY); g=cv2.convertScaleAbs(g,alpha=1.18,beta=-26); g=cv2.warpAffine(g,np.float32([[z,0,W/2*(1-z)],[0,z,700*(1-z)]]),(W,H)); fr=cv2.merge([g]*3); fr=cv2.multiply(fr,VIG,scale=1/255)
    for x,y,r,vx,vy,o in BK: addspr(fr,dot(r,(255,28,30),o),x+vx*t,y+vy*t)
    return fr
