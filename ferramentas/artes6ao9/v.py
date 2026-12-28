import sys,os,math,subprocess,wave,json
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1080,1920,30
LIL='/home/claude/fonts/LilitaOne-Regular.ttf'
def F(s):return ImageFont.truetype(LIL,s)
cl=lambda x,a=0.,b=1.:max(a,min(b,x))
def ez(x):x=cl(x);return x*x*(3-2*x)
def eo(x):x=cl(x);return 1-(1-x)**3
def back(x):x=cl(x);return 1+2.2*(x-1)**3+1.2*(x-1)**2
mixv=lambda a,b,k:tuple(p+(q-p)*k for p,q in zip(a,b))
# ---------- 3D
class Cam:
    def __init__(s,pos,look,fov=42,up=(0,1,0.001),off=(0,0)):
        p=np.array(pos,float);f=np.array(look,float)-p;f/=np.linalg.norm(f)
        u=np.array((0,0,1.)) if abs(f[2])<.985 else np.array((0,1.,0))
        k=cl((abs(f[2])-.9)/.09);u=(1-k)*np.array((0,0,1.))+k*np.array(up,float)
        r=np.cross(f,u);r/=np.linalg.norm(r);v=np.cross(r,f)
        s.R=np.array([r,-v,f]);s.p=p;s.fl=W/2/math.tan(math.radians(fov/2));s.off=off
    def pr(s,P):
        q=(np.asarray(P,float)-s.p)@s.R.T;z=np.maximum(q[:,2],.05);return np.stack([q[:,0]/z*s.fl+W/2+s.off[0],q[:,1]/z*s.fl+H/2+s.off[1]],1),q[:,2]
MIP={}
def load(n):
    if n not in MIP:
        im=cv2.imread(n) if isinstance(n,str) and '/' in n else cv2.imread(f'vp/{n}.png')
        L=[im]
        while min(L[-1].shape[:2])>90:L.append(cv2.pyrDown(L[-1]))
        MIP[n]=L
    return MIP[n]
def reg(n,im):
    L=[im]
    while min(L[-1].shape[:2])>90:L.append(cv2.pyrDown(L[-1]))
    MIP[n]=L
def quad(fr,n,P,cam,lum=1.):
    """P: 4 cantos 3D (sup-esq, sup-dir, inf-dir, inf-esq)"""
    q,z=cam.pr(P)
    if (z<1).any():return
    x0,y0=np.floor(q.min(0)).astype(int)-1;x1,y1=np.ceil(q.max(0)).astype(int)+2
    x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
    if x1-x0<2 or y1-y0<2:return
    L=load(n);wd=max(np.linalg.norm(q[1]-q[0]),np.linalg.norm(q[2]-q[3]),1);hd=max(np.linalg.norm(q[3]-q[0]),np.linalg.norm(q[2]-q[1]),1)
    i=0
    while i+1<len(L) and L[i+1].shape[1]>wd*1.0 and L[i+1].shape[0]>hd*.95:i+=1
    t=L[i];h,w=t.shape[:2]
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(q-[x0,y0]))
    s=(x1-x0,y1-y0);im=cv2.warpPerspective(t,M,s,flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    m=np.zeros((s[1],s[0]),np.uint8);cv2.fillConvexPoly(m,np.round((q-[x0,y0])*16).astype(np.int32),255,cv2.LINE_AA,4)
    if lum!=1:im=cv2.convertScaleAbs(im,alpha=lum)
    r=fr[y0:y1,x0:x1];m3=cv2.merge([m]*3)
    fr[y0:y1,x0:x1]=cv2.add(cv2.multiply(im,m3,scale=1/255),cv2.multiply(r,255-m3,scale=1/255))
A4=(21.,29.7)
def corners(cx,cy,z=0.02,rot=0,w=21.,h=29.7,tilt=0,roll=0):
    P=np.array([[-w/2,h/2,0],[w/2,h/2,0],[w/2,-h/2,0],[-w/2,-h/2,0]])
    a=math.radians(tilt);P=P@np.array([[1,0,0],[0,math.cos(a),math.sin(a)],[0,-math.sin(a),math.cos(a)]])
    a=math.radians(roll);P=P@np.array([[math.cos(a),0,math.sin(a)],[0,1,0],[-math.sin(a),0,math.cos(a)]])
    a=math.radians(rot);P=P@np.array([[math.cos(a),math.sin(a),0],[-math.sin(a),math.cos(a),0],[0,0,1]])
    return P+[cx,cy,z]
def shadow(fr,Ps,cam,k=.5):
    m=np.zeros((H//4,W//4),np.uint8);b=2.
    for P in Ps:
        z=np.maximum(P[:,2],0);S=P.copy();S[:,0]+=.35+z*.45;S[:,1]-=.25+z*.3;S[:,2]=0
        q,zz=cam.pr(S)
        if (zz<1).any():continue
        cv2.fillConvexPoly(m,np.round(q/4*16).astype(np.int32),255,cv2.LINE_AA,4);b=max(b,1.6+z.mean()*.9)
    m=cv2.GaussianBlur(m,(0,0),min(b,14));m=cv2.resize(m,(W,H),interpolation=cv2.INTER_LINEAR)
    m=cv2.convertScaleAbs(m,alpha=k);return cv2.multiply(fr,cv2.merge([255-m]*3),scale=1/255)
DESK=140.
def desk(cam,blurfar=False,dim=1.):
    L=load('/home/claude/a69/vp/desk.jpg');t=L[1] if L[0].shape[0]>1600 else L[0];h,w=t.shape[:2];D=DESK/2
    q,z=cam.pr([[-D,D,0],[D,D,0],[D,-D,0],[-D,-D,0]])
    # homografia direta do plano z=0 (vale mesmo com cantos atrás da câmera)
    K=np.array([[cam.fl,0,W/2+cam.off[0]],[0,cam.fl,H/2+cam.off[1]],[0,0,1.]])
    Hm=K@np.column_stack([cam.R[:,0],cam.R[:,1],-cam.R@cam.p])
    T=np.array([[DESK/w,0,-D],[0,-DESK/h,D],[0,0,1.]])
    fr=cv2.warpPerspective(t,Hm@T,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    if blurfar:
        s=cv2.resize(fr,(W//6,H//6),interpolation=cv2.INTER_AREA);s=cv2.GaussianBlur(s,(0,0),4);b=cv2.resize(s,(W,H),interpolation=cv2.INTER_CUBIC)
        a=np.clip((760-np.arange(H))/420.,0,1);a=(a*255).astype(np.uint8);a=cv2.merge([np.repeat(a[:,None],W,1)]*3)
        fr=cv2.add(cv2.multiply(b,a,scale=1/255),cv2.multiply(fr,255-a,scale=1/255))
    return cv2.convertScaleAbs(fr,alpha=dim) if dim!=1 else fr
yy,xx=np.mgrid[0:H//8,0:W//8].astype(np.float32)
v=np.clip(1.06-.34*(((xx/(W/8)-.35)*1.05)**2+((yy/(H/8)-.40)*1.1)**2)*1.5,.4,1)
VIG=cv2.merge([(cv2.resize(v,(W,H))*255).astype(np.uint8)]*3)
def scene(cam,sheets,blurfar=False,dim=1.):
    fr=desk(cam,blurfar,dim)
    low=[s for s in sheets if s[1][:,2].mean()<.6];hi=[s for s in sheets if s[1][:,2].mean()>=.6]
    for s in low:
        fr=shadow(fr,[s[1]],cam,.42) if len(low)<8 else fr;quad(fr,s[0],s[1],cam,s[2] if len(s)>2 else .97)
    if len(low)>=8:pass
    for s in hi:fr=shadow(fr,[s[1]],cam,.36);quad(fr,s[0],s[1],cam,s[2] if len(s)>2 else .98)
    return cv2.multiply(fr,VIG,scale=1/255)
# ---------- sprites
def sprite(im):
    a=np.array(im.convert('RGBA'));al=a[...,3:].astype(np.uint16);return ((a[...,2::-1].astype(np.uint16)*al)//255).astype(np.uint8),a[...,3].copy()
def paste(fr,sp,cx,cy,s=1.,op=1.):
    pm,al=sp
    if s<=.02 or op<=.01:return
    if abs(s-1)>.004:d=(max(1,int(al.shape[1]*s)),max(1,int(al.shape[0]*s)));f=cv2.INTER_AREA if s<.7 else cv2.INTER_LINEAR;pm=cv2.resize(pm,d,interpolation=f);al=cv2.resize(al,d,interpolation=f)
    h,w=al.shape;x,y=int(cx-w/2),int(cy-h/2);x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0:return
    p=pm[y0-y:y1-y,x0-x:x1-x];a=al[y0-y:y1-y,x0-x:x1-x]
    if op<1:p=cv2.convertScaleAbs(p,alpha=op);a=cv2.convertScaleAbs(a,alpha=op)
    fr[y0:y1,x0:x1]=cv2.add(cv2.multiply(fr[y0:y1,x0:x1],cv2.merge([255-a]*3),scale=1/255),p)
C={}
def cache(fn):
    def g(*a):
        k=(fn.__name__,)+a
        if k not in C:C[k]=fn(*a)
        return C[k]
    return g
@cache
def cap(t,size=88,mw=860):
    toks=[];hl=False
    for part in t.split('*'):
        toks+=[(w,hl) for w in part.split()];hl=not hl
    f=F(size);sp=f.getlength(' ');L=[[]];lw=0
    for w,h in toks:
        l=f.getlength(w)
        glue=w in('!','?','.',',')
        if L[-1] and lw+sp+l>mw:L.append([]);lw=0
        lw+=(sp if L[-1] else 0)+l;L[-1].append((w,h,l))
    lh=int(size*1.12);im=Image.new('RGBA',(W,lh*len(L)+50),(0,0,0,0));d=ImageDraw.Draw(im)
    for ps in(0,1):
        for i,ln in enumerate(L):
            x=(W-sum(l for *_,l in ln)-sp*(len(ln)-1))/2
            for w,h,l in ln:
                if ps==0:d.text((x+3,20+i*lh+7),w,font=f,fill=(0,0,0,130),stroke_width=13,stroke_fill=(0,0,0,130))
                else:d.text((x,20+i*lh),w,font=f,fill=(255,214,10) if h else (255,255,255),stroke_width=12,stroke_fill=(24,16,40))
                x+=l+sp
    return sprite(im)
@cache
def pill(t,size,bg,fg):
    f=F(size);w=int(f.getlength(t))+size;h=int(size*1.55);im=Image.new('RGBA',(w+20,h+20),(0,0,0,0));d=ImageDraw.Draw(im)
    d.rounded_rectangle((8,12,w+10,h+16),h//2,fill=(0,0,0,90));d.rounded_rectangle((5,5,w+7,h+9),h//2,fill=bg);d.text((6+w/2,7+h/2),t,font=f,fill=fg,anchor='mm');return sprite(im)
@cache
def big(t,size,fg,st):
    f=F(size);w=int(f.getlength(t))+80;im=Image.new('RGBA',(w,int(size*1.35)),(0,0,0,0));d=ImageDraw.Draw(im);d.text((w/2+5,size*.67+10),t,font=f,fill=(0,0,0,120),stroke_width=16,stroke_fill=(0,0,0,120),anchor='mm');d.text((w/2,size*.67),t,font=f,fill=fg,stroke_width=16,stroke_fill=st,anchor='mm');return sprite(im)
def _logo():
    l=Image.open('/home/claude/brand/logo.png').convert('RGBA');l=l.crop(l.getbbox());l.thumbnail((190,120),Image.LANCZOS);w,h=l.width+36,l.height+28
    im=Image.new('RGBA',(w+8,h+10),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((4,8,w+4,h+8),26,fill=(0,0,0,80));d.rounded_rectangle((2,2,w+2,h+2),26,fill=(255,255,255,255));im.alpha_composite(l,(20,16));return sprite(im)
LOGO=_logo()
NOTE=None
def note(fr):
    global NOTE
    if NOTE is None:
        f=ImageFont.truetype('/home/claude/fonts/Nunito.ttf',30);t='Simulação ilustrativa';w=int(f.getlength(t))+30;im=Image.new('RGBA',(w,48),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w,47),14,fill=(0,0,0,120));d.text((w/2,24),t,font=f,fill=(255,255,255,235),anchor='mm');NOTE=sprite(im)
    paste(fr,NOTE,W-190,300)
def grad(c1,c2):
    k=np.linspace(0,1,H)[:,None,None];a=(np.array(c1[::-1])*(1-k)+np.array(c2[::-1])*k);return np.repeat(a,W,1).astype(np.uint8)
def ribbon(fr,t,s=1.):paste(fr,pill(t,54,(255,255,255,255),(36,20,60)),W/2,1130,s)
def cta(fr,t,bt=0):
    fr[:]=grad((60,20,120),(20,8,60))
    for i,n in enumerate(['6-1','7-1','8-1','9-1']):
        k=back((t-.05-i*.08)/.35);im=load(n)[1];h=int(330*im.shape[0]/im.shape[1])
        if k>0:s=cv2.resize(im,(330,h),interpolation=cv2.INTER_AREA);R=Image.new('RGBA',(350,h+20),(0,0,0,0));R.paste(Image.fromarray(s[:,:,::-1]),(10,10));key=('cv',i);C.setdefault(key,sprite(R.rotate([4,-3,-4,3][i],expand=True,resample=Image.BICUBIC)));paste(fr,C[key],[330,750,330,750][i],[720,720,1085,1085][i],.78*k)
    paste(fr,big('Artes 6º ao 9º Ano',112,(255,255,255),(24,8,60)),W/2,480,eo(t/.3));paste(fr,LOGO,W/2,320,1.25)
    paste(fr,pill('536 páginas · PDF + PowerPoint · BNCC',46,(255,214,10,255),(36,20,60)),W/2,1310,eo((t-.25)/.3))
    b=1+.05*math.sin(t*7);paste(fr,pill('VER DETALHES',86,(20,200,110,255),(255,255,255)),W/2,1450,eo((t-.4)/.3)*b)
def render(shots,caps,dur,out,a,b,nologo=()):
    tmp=out+f'_{a}.tmp.mp4';p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-g','60',tmp],stdin=subprocess.PIPE)
    for i in range(a,b):p.stdin.write(cv2.cvtColor(frame(shots,caps,i/FPS),cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close();assert p.wait()==0;os.rename(tmp,out+f'_{a}.mp4')
def frame(shots,caps,t):
    k=max(i for i,s in enumerate(shots) if s[0]<=t+1e-6);t0,fn=shots[k][:2];o=shots[k][2] if len(shots[k])>2 else {}
    fr=np.ascontiguousarray(fn(t-t0,t))
    if o.get('note'):note(fr)
    if not o.get('nologo'):paste(fr,LOGO,150,300)
    for c in caps:
        if c[0]<=t<c[1]:s=cap(c[2]);paste(fr,s,W/2,c[3] if len(c)>3 else 1400,.86+.14*eo((t-c[0])/.14))
    return fr
