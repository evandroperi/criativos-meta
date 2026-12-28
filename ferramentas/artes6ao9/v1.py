from v import *
T='torre';PX=lambda x,y:(x/1157*21-10.5,14.85-y/1637*29.7)
CX=PX(411,0)[0];C0=(CX,-14.85-17,24.)
TW=(PX(470,0)[0],PX(0,900)[1],0)
tor=(T,corners(0,0))
def c0(t,push=0):return Cam((C0[0]+.35*math.sin(t*1.1),C0[1],C0[2]+.25*math.sin(t*.8)),(TW[0],TW[1]+1.5-push*.5,1.),36-5*push,off=(20,-110))
def s1(t,T_):
    k=ez((t)/4.6);return scene(c0(t,k),[tor],True)
def lerpcam(a,b,k,f0,f1):
    # posição em arco
    p=mixv(a[0],b[0],k);p=(p[0],p[1],p[2]+9*math.sin(math.pi*k));l=mixv(a[1],b[1],k);return Cam(p,l,f0+(f1-f0)*k,off=(20*(1-k),-110-40*k))
def s2(t,T_):
    A=(C0,(TW[0],TW[1]+1,1.));B=((0,-2.,58),(0,.3,0));D=((34,6,27),(0,0,0))
    if t<3.4:return scene(lerpcam(A,B,ez((t-.1)/2.3),31,28),[tor])
    k=ez((t-3.4)/2.6);p=mixv(B[0],D[0],k);return scene(Cam((p[0],p[1],p[2]),mixv(B[1],D[1],k),28+6*k,off=(0,-150)),[tor])
def phone(fr,scr,cx,cy,s):
    w,h=int(560*s),int(1120*s);b=int(20*s)
    if w>1500:fr[:]=scr;return
    m=Image.new('RGBA',(w+2*b+40,h+2*b+50),(0,0,0,0));d=ImageDraw.Draw(m);r=int(74*s)
    d.rounded_rectangle((14,24,w+2*b+30,h+2*b+44),r,fill=(0,0,0,70));d.rounded_rectangle((10,10,w+2*b+10,h+2*b+10),r,fill=(28,28,32,255));d.rounded_rectangle((13,13,w+2*b+7,h+2*b+7),r-3,outline=(120,120,130,255),width=3)
    q=scr[:, (W-960)//2:(W+960)//2] ;q=cv2.resize(q,(w,h),interpolation=cv2.INTER_AREA);sm=Image.new('L',(w,h),0);ImageDraw.Draw(sm).rounded_rectangle((0,0,w-1,h-1),r-b,fill=255)
    m.paste(Image.fromarray(q[:,:,::-1]),(10+b,10+b),sm);d.rounded_rectangle((10+b+w//2-int(60*s),10+b+int(18*s),10+b+w//2+int(60*s),10+b+int(46*s)),int(14*s),fill=(10,10,12,255));paste(fr,sprite(m),cx,cy)
def s3(t,T_):
    bg=scene(Cam((-24+3*t,-36,40),(0,-1,0),44,off=(0,-60)),[tor]);k=eo((t-.2)/.7);z=ez((t-3.1)/.9);s=1.0+z*1.05
    scr=scene(c0(t,.55),[tor],True)
    if z>=.999:return scr
    phone(bg,scr,W/2,H+700-(H+700-790)*k+z*170,s);return bg
def s4(t,T_):
    k=ez(t/3.4);return scene(Cam((-5+10*k,-20,56-4*k),(-3+6*k,0,0),44,off=(0,-150)),[('6-69',corners(-11.5,0,.02,2)),(T,corners(12.5,-.5,.02,-3))])
def pan(n,t,d,y0,y1,rot=0,z0=33,z1=27):
    k=ez(t/d);return scene(Cam((2-3*k,y0+(y1-y0)*k-13,z0+(z1-z0)*k),(0,y0+(y1-y0)*k,0),40,off=(0,-170)),[(n,corners(0,0,.02,rot))])
def s5(t,T_):return pan('6-8',t,3.9,6,2,1.5)
def s6(t,T_):return pan('8-64',t,3.3,6.5,2,-1.5)
AS=None
def s7(t,T_):
    global AS
    fr=pan('9-22',t,4,6,2,1)
    if AS is None:
        i=Image.open('c/51_6.png').convert('RGBA');AS=sprite(i.resize((780,int(780*i.height/i.width)),Image.LANCZOS))
    k=back((t-1.5)/.5)
    if t>1.5:fr=cv2.convertScaleAbs(fr,alpha=1-.35*cl((t-1.5)/.3));paste(fr,AS,W/2,690,k*(1+.02*math.sin(t*6)))
    return fr
MO=['6-39','7-78','8-10','9-106','6-65','7-92','8-80','9-52','6-111','7-24','8-78','9-22']
def drop(n,cx,cy,r,t,z0=26):
    k=cl(t/.32)
    return None if t<=0 else (n,corners(cx,cy,.03+z0*(1-k*k),r+14*(1-k),tilt=(1-k)*16))
def s8(t,T_):
    L=[drop(n,-24+16*(i%4),20-22*(i//4)+0,[3,-4,2,-3,4,-2][i%6],t-.02-i*.09) for i,n in enumerate(MO)];return scene(Cam((0,-14,92-5*t),(0,-1,0),42),[x for x in L if x])
def s9(t,T_):
    L=[drop('7-78',-4,3,5,t-.05),drop('7-92',4,-2,-6,t-1.0),drop('6-111',-1,1,2,t-1.9)];return scene(Cam((0,-16,48-2.2*t),(0,-1,0),42,off=(0,-120)),[x for x in L if x])
def tag(fr,t,x,y,k,bg=(255,214,10,255),fg=(36,20,60),s=50):paste(fr,pill(t,s,bg,fg),x,y,eo(k))
def s10(t,T_):
    pos=[(-11.6,15.8),(11.6,15.8),(-11.6,-15.8),(11.6,-15.8)];cam=Cam((0,-7,92-3*t),(0,-1.5,0),38.5,off=(0,-190))
    fr=scene(cam,[x for x in [drop(f'{6+i}-1',*pos[i],[1,-1,-1,1][i],t-.05-i*.22) for i in range(4)] if x])
    for i in range(4):
        q,_=cam.pr([[pos[i][0],pos[i][1]-11.5,0]]);tag(fr,f'{6+i}º ano · {[138,133,133,132][i]} pág.',q[0][0],q[0][1],(t-.5-i*.22)/.25,s=44)
    return fr
WALL=['6-14','7-66','8-64','9-22','6-39','7-92','8-10','9-52','6-24','7-78','8-80','9-106','6-111','7-24','8-78','6-99','6-65','6-16']
def wall(t,dim=.5,sp=5):
    S=[(WALL[(i*5+j)%18],corners(-34.5+23*i,48-32*j+((t*sp+i*9)%32)-16+[0,8,0,8][i%4]*0,.02,0),dim) for i in range(4) for j in range(4)]
    fr=desk(Cam((0,-10,80),(0,0,0),40),dim=dim);c=Cam((0,-10,80),(0,0,0),40)
    for n,P,l in S:quad(fr,n,P,c,l)
    return fr
def s11(t,T_):
    fr=wall(t);n=round(536*eo(t/1.1));paste(fr,big(str(n),420,(255,214,10),(36,20,60)),W/2,640,1);paste(fr,big('páginas',150,(255,255,255),(36,20,60)),W/2,890,eo((t-.7)/.3))
    if t>2.2:
        fr=scene(Cam((0,-16,56-2*(t-2.2)),(0,-1,0),44,off=(0,-120)),[x for x in [drop('6-124',-9,2,3,t-2.25),drop('6-128',9.5,-1,-3,t-3.05)] if x])
    return fr
def s12(t,T_):
    fr=scene(Cam((-6+4*t,-15,44),(-2+1.2*t,0,0),46,off=(0,-100)),[('7-1',corners(-11,0,.02,-3)),('8-64',corners(12,0,.02,3))]);
    tag(fr,'PDF para imprimir',W/2,560,(t-.6)/.25,(226,44,44,255),(255,255,255),76);tag(fr,'PowerPoint para editar',W/2,860,(t-2.2)/.25,(240,110,30,255),(255,255,255),70);return fr
def s13(t,T_):return scene(c0(t+2,ez(t/3.9)*.9),[tor],True)
def s14(t,T_):
    fr=np.zeros((H,W,3),np.uint8);cta(fr,t);return fr
N={'note':1}
SH=[(0,s1,N),(4.55,s2,N),(11.35,s3,N),(16.25,s4,N),(19.6,s5),(23.45,s6),(26.75,s7),(30.85,s8),(33.45,s9),(37.2,s10),(41.95,s11),(46.75,s12),(51.15,s13,N),(55.05,s14,{'nologo':1})]
CP=[(0,2.45,'Essa torre *não existe!*'),(2.45,4.55,'Pode olhar *de novo*'),(4.55,6.0,'É só um *desenho*'),(6.0,8.1,'numa *folha de papel*'),(8.1,11.35,'De lado, fica todo *esticado*'),(11.35,13.0,'Mas no *ângulo certo...*',1560),(13.0,14.3,'*olha!*',1560),(14.3,16.25,'Ela fica *em pé!*',1560),(16.25,19.6,'Quem desenha é o aluno do *6º ano*'),(19.6,21.1,'Tem a *coruja*'),(21.1,23.45,'que começa com um *círculo*'),(23.45,24.45,'O *retrato*'),(24.45,26.75,'que começa com um *oval*'),(26.75,28.35,'E a letra de *grafite*'),(28.35,30.85,'que parece *pular do muro!*'),(30.85,33.45,'E Arte *não é só desenho*',1400),(33.45,34.5,'Tem *música*'),(34.5,35.4,'tem *dança*'),(35.4,37.2,'e tem *teatro!*'),(37.2,39.95,'*4 cadernos,* um para cada ano',1420),(39.95,41.95,'do *6º ao 9º*',1420),(44.15,45.2,'com *plano de aula*',1420),(45.2,46.75,'e *gabarito*',1420),(46.75,48.7,'Dá para *imprimir*'),(48.7,51.15,'ou *mudar no PowerPoint*'),(51.15,52.2,'*Professora,*'),(52.2,55.05,'qual vai ser a *primeira* da sua turma?')]
DUR=58.6
if __name__=='__main__':
    if sys.argv[1]=='f':
        for s in sys.argv[2:]:cv2.imwrite(f'fr/v1_{float(s):05.1f}.jpg',frame(SH,CP,float(s)))
    else:render(SH,CP,DUR,'vo/v1',int(sys.argv[2]),int(sys.argv[3]))
