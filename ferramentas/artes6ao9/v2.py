from v import *
from v1 import drop,wall,tag
def off(t):return t+(0 if t<6.9 else 1.6 if t<8.95 else 3.2 if t<11.2 else 4.4)
AR=cv2.imread('c/arara.jpg');h0,w0=AR.shape[:2]
# ponto branco: achado na folha
def ponto():
    g=cv2.cvtColor(AR,cv2.COLOR_BGR2GRAY);y0,y1,x0,x1=int(h0*.45),int(h0*.6),int(w0*.42),int(w0*.58);c=cv2.HoughCircles(cv2.GaussianBlur(g[y0:y1,x0:x1],(3,3),0),cv2.HOUGH_GRADIENT,1,50,param1=120,param2=12,minRadius=8,maxRadius=24)
    return (x0+c[0][0][0],y0+c[0][0][1]) if c is not None else (w0/2,h0/2)
PT=(492,573);S0=1180/w0;DX,DY=540,800
def arara(t):
    M=np.float32([[S0,0,DX-PT[0]*S0],[0,S0,DY-PT[1]*S0]]);return cv2.warpAffine(AR,M,(W,H),flags=cv2.INTER_AREA,borderValue=(0,0,0))
ARF=None
def s1(t,T):
    global ARF
    if ARF is None:ARF=arara(0)
    fr=ARF.copy();cv2.circle(fr,(DX,DY),15,(255,255,255),-1,cv2.LINE_AA);cv2.circle(fr,(DX,DY),17,(0,0,0),3,cv2.LINE_AA)
    if t<5:
        r=(t*1.2)%1;cv2.circle(fr,(DX,DY),int(30+70*r),(255,255,255),max(1,int(6*(1-r))),cv2.LINE_AA)
    # anel do tempo
    cv2.ellipse(fr,(W//2,1600),(64,64),-90,0,360,(70,70,70),12,cv2.LINE_AA);cv2.ellipse(fr,(W//2,1600),(64,64),-90,0,360*cl(t/13.3),(10,214,255),12,cv2.LINE_AA);paste(fr,num(str(max(1,math.ceil(13.3-t)))),W/2,1600);return fr
@cache
def num(t):
    im=Image.new('RGBA',(120,90),(0,0,0,0));ImageDraw.Draw(im).text((60,45),t,font=F(64),fill=(255,255,255),anchor='mm');return sprite(im)
def s2(t,T):
    fr=np.full((H,W,3),255,np.uint8);cv2.circle(fr,(DX,DY),13,(0,0,0),-1,cv2.LINE_AA);return fr
PXY=lambda x,y:(x/1157*21-10.5,14.85-y/1637*29.7)
reg('neg',cv2.convertScaleAbs(255-AR))
def s3(t,T):
    k=ez(t/8);cam=Cam((3-5*k,-20,40-7*k),(1.5*0,2.5,0),40,off=(0,-150));fr=scene(cam,[('6-24',corners(0,0,.02,1.2*0))])
    if 1.6<t:
        a=PXY(594+8,632);b=PXY(1070-8,1186);wd=b[0]-a[0];hh=wd*h0/w0;P=np.array([[a[0],a[1]-.2,.03],[b[0],a[1]-.2,.03],[b[0],a[1]-.2-hh,.03],[a[0],a[1]-.2-hh,.03]])
        f2=fr.copy();quad(f2,'neg',P,cam,.95);o=ez((t-1.6)/.8);fr=cv2.addWeighted(f2,o,fr,1-o,0)
    return fr
CA=cv2.imread('c/cao.jpg');hc,wc=CA.shape[:2];a_,b_=int(wc*.3386),int(wc*.661);m_=(a_+b_)//2
for n,x0,x1 in(('p1',0,a_),('p2',a_,m_),('p3',m_,b_),('p4',b_,wc)):reg(n,CA[:, x0:x1])
UW=28/wc;ch=hc*UW
def s4(t,T):
    k=ez((t-2.0)/1.0)-ez((t-4.05)/.5)*0;A=a_*UW;M2=(b_-a_)/2*UW;th=k*math.pi/2;dx=M2*math.cos(th);dz=M2*math.sin(th);R=(wc-b_)*UW
    tot=A+2*dx+R;x=-tot/2;z=9.;y1=ch/2;y0=-ch/2
    q=lambda xa,za,xb,zb:np.array([[xa,y1,za],[xb,y1,zb],[xb,y0,zb],[xa,y0,za]],float)
    cam=Cam((3*math.sin(t*.8),-17,55-9*k),(0,1.5,5),35,off=(0,-130));fr=desk(cam);X=x+A
    fr=shadow(fr,[q(x,z,x+tot,z)],cam,.4)
    if k<.98:quad(fr,'p2',q(X,z,X+dx,z-dz),cam,.95-.35*k);quad(fr,'p3',q(X+dx,z-dz,X+2*dx,z),cam,.95-.2*k)
    quad(fr,'p1',q(x,z,X,z),cam,.98);quad(fr,'p4',q(X+2*dx,z,x+tot,z),cam,.98);return cv2.multiply(fr,VIG,scale=1/255)
RO=cv2.imread('c/rostos.jpg');s_=RO.shape[1]/440
def st(i,j):
    x,y=(15,151,288)[i%3],(5,182)[i//3];y0,y1=((8,72),(72,110),(110,170))[j];q=RO[int((y+y0)*s_):int((y+y1)*s_),int((x+3)*s_):int((x+133)*s_)];return cv2.resize(q,(860,int((y1-y0)*860/130)),interpolation=cv2.INTER_CUBIC)
SX={(i,j):st(i,j) for i in range(5) for j in range(3)}
def faces(t,rate=2.6):
    im=np.full((sum(SX[0,j].shape[0] for j in range(3)),860,3),255,np.uint8);y=0
    for j in range(3):
        u=t*rate+j*.37;n=int(u);f=u-n;cur=SX[(n*(j+1)+j)%5,j];nx=SX[((n+1)*(j+1)+j)%5,j];h=cur.shape[0];im[y:y+h]=cur
        if f>.6:
            g=(f-.6)/.4;im[y:y+h]=nx;w=max(2,int(860*math.cos(g*math.pi/2)));im[y:y+h,:w]=cv2.convertScaleAbs(cv2.resize(cur,(w,h)),alpha=1-.25*g)
        cv2.line(im,(0,y+h-1),(860,y+h-1),(170,170,170),2);y+=h
    return im
def card(fr,im,cx,cy,s=1.,rot=0):
    if s!=1:im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    h,w=im.shape[:2];x,y=int(cx-w/2),int(cy-h/2);cv2.rectangle(fr,(x-22,y-14),(x+w+22,y+h+30),tuple(int(c*.72) for c in fr[min(H-1,y+h+20),40].tolist()),-1);cv2.rectangle(fr,(x-20,y-20),(x+w+20,y+h+20),(255,255,255),-1);fr[y:y+h,x:x+w]=im
def s5(t,T):
    fr=grad((255,140,190),(255,90,160));card(fr,faces(t),W/2,800,.93)
    if t>1.6:paste(fr,big('125',300,(255,214,10),(74,11,44)),W/2,1490,back((t-1.6)/.4))
    return fr
BO=cv2.imread('v3/6-99.png');bh,bw=BO.shape[:2]
def bon(i):
    x0,x1,y0,y1=bw*25/326,bw*301/326,bh*131/461,bh*408/461;cw,c_=(x1-x0)/4,(y1-y0)/3;X=int(x0+cw*(i%4)+7);Y=int(y0+c_*(i//4)+9);q=BO[Y:int(Y+c_-16),X:int(X+cw-13)].copy();q[:int(q.shape[0]*.17),int(q.shape[1]*.66):]=255;return cv2.resize(q,(760,int(760*q.shape[0]/q.shape[1])),interpolation=cv2.INTER_CUBIC)
BN=[bon(i) for i in range(12)]
def s6(t,T):
    fr=grad((255,206,40),(255,160,20));
    for k in(3,2,1):cv2.rectangle(fr,(140+k*9,290+k*9),(940+k*9,1345+k*9),(225-k*18,)*3,-1)
    card(fr,BN[int(t*11)%12],W/2,810);return fr
DI=cv2.imread('v3/8-80.png');dh,dw=DI.shape[:2];R0=int(dw*.2225);dcx,dcy=dw*.5,dh*(205.5/461)
def _dc():
    # centro exato pelo contorno do disco
    g=cv2.cvtColor(DI,cv2.COLOR_BGR2GRAY);y0,y1=int(dcy-R0*1.12),int(dcy+R0*1.12);x0,x1=int(dcx-R0*1.12),int(dcx+R0*1.12);m=(g[y0:y1,x0:x1]<120).astype(np.uint8);ys,xs=np.where(m);return x0+(xs.min()+xs.max())/2,y0+(ys.min()+ys.max())/2,(xs.max()-xs.min())/2
DC=_dc()
def disc(ang,D):
    s=D/2/DC[2];M=cv2.getRotationMatrix2D((DC[0],DC[1]),ang,s);M[0,2]+=D/2-DC[0];M[1,2]+=D/2-DC[1];return cv2.warpAffine(DI,M,(D,D),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderValue=(255,255,255))
def cir(fr,im,cx,cy):
    D=im.shape[0];m=np.zeros((D,D),np.uint8);cv2.circle(m,(D//2,D//2),D//2-3,255,-1,cv2.LINE_AA);m=cv2.merge([m]*3);x,y=int(cx-D/2),int(cy-D/2);r=fr[y:y+D,x:x+D];fr[y:y+D,x:x+D]=cv2.add(cv2.multiply(im,m,scale=1/255),cv2.multiply(r,255-m,scale=1/255))
def s7(t,T):fr=grad((108,60,220),(50,20,120));cir(fr,disc(-t*180,980),W/2,800);return fr
def s8(t,T):
    fr=wall(t+3);paste(fr,big('34',560,(255,214,10),(36,20,60)),W/2,680,back(t/.4));paste(fr,big('folhas assim',130,(255,255,255),(36,20,60)),W/2,1010,eo((t-.6)/.3));return fr
def s9(t,T):
    L=[drop('6-39',-5,3,6,t-.5),drop('6-65',4,0,-5,t-1.1),drop('6-14',-3,-1,3,t-2.2),drop('6-15',5,2,-4,t-3.3),drop('6-16',0,0,2,t-4.1)];return scene(Cam((0,-16,50-1.6*t),(0,-1,0),43,off=(0,-130)),[x for x in L if x])
from v1 import s10,s11 as pag
def s11(t,T):
    if t<2.1:return pag(t,T)
    return scene(Cam((0,-16,56-2*(t-2.1)),(0,-1,0),44,off=(0,-120)),[x for x in [drop('7-118',-9,2,3,t-2.12),drop('6-128',9.5,-1,-3,t-2.55)] if x])
def s12(t,T):
    fr=grad((30,60,150),(14,22,70));g=[(290,560),(790,560),(290,1060),(790,1060)]
    for k,(x,y) in enumerate(g):
        if t<k*.12:continue
        cv2.rectangle(fr,(x-225,y-225),(x+225,y+225),(255,255,255),-1)
        if k==0:q=cv2.resize(AR,(410,int(410*h0/w0)))[20:430];fr[y-205:y-205+q.shape[0],x-205:x+205]=q
        if k==1:f=faces(t,3);q=cv2.resize(f,(int(f.shape[1]*410/f.shape[0]),410),interpolation=cv2.INTER_AREA);w=q.shape[1];fr[y-205:y+205,x-w//2:x-w//2+w]=q
        if k==2:f=BN[int(t*11)%12];q=cv2.resize(f,(int(f.shape[1]*420/f.shape[0]),420),interpolation=cv2.INTER_AREA);w=q.shape[1];fr[y-210:y+210,x-w//2:x-w//2+w]=q
        if k==3:cir(fr,disc(-t*180,410),x,y)
    return fr
def s13(t,T):fr=np.zeros((H,W,3),np.uint8);cta(fr,t);return fr
N={'note':1}
SH=[(0,s1),(13.3,s2,{'nologo':1}),(18.45,s3),(27.0,s4,N),(31.85,s5,N),(36.05,s6,N),(38.95,s7,N),(42.05,s8),(45.05,s9),(51.85,s10),(55.65,s11),(60.05,s12,N),(64.15,s13,{'nologo':1})]
CP=[(0,1.6,'*Não pisca!*'),(1.6,5.0,'Olha pro *pontinho branco*'),(5.0,8.7,'Continua *olhando...*'),(8.7,12.5,'Mais um *pouquinho...*'),(12.5,13.3,'Agora...'),(13.3,14.9,'*Olha aqui!*',1400),(16.0,18.45,'Viu ela de *outra cor?*',1400),(18.45,20.8,'Essa arara *não existe*'),(20.8,23.4,'Quem inventou foi o *seu olho!*'),(23.4,27.0,'É uma folha de *Arte do 6º ano*'),(27.0,29.0,'O *cachorro comprido*'),(29.0,31.85,'*encolhe* quando dobra a folha'),(31.85,33.4,'*5 rostos* que viram'),(36.05,38.95,'O boneco que *pula de verdade*',1500),(38.95,42.05,'O disco que parece *um túnel!*',1450),(45.05,46.35,'Ainda tem *jogo*'),(46.35,47.45,'*laboratório*'),(47.45,48.55,'*mapa mental*'),(48.55,49.4,'*avaliação*'),(49.4,51.85,'e *atividade adaptada*'),(51.85,53.3,'*4 cadernos*',1420),(53.3,55.65,'do *6º ao 9º ano*',1420),(57.75,60.05,'com *plano e gabarito*',1420),(60.05,61.0,'*Professora,*',1430),(61.0,64.15,'qual truque vem *primeiro?*',1430)]
# túnel
DUR=67.3
if __name__=='__main__':
    if sys.argv[1]=='f':
        for s in sys.argv[2:]:cv2.imwrite(f'fr/v2_{float(s):05.1f}.jpg',frame(SH,CP,float(s)))
    else:render(SH,CP,DUR,'vo/v2',int(sys.argv[2]),int(sys.argv[3]))
