import sys, random, math
sys.path.insert(0,'/home/claude/va_ads')
import importlib.util as _u
_sp=_u.spec_from_file_location('vabase','/home/claude/va_ads/base.py'); B=_u.module_from_spec(_sp); _sp.loader.exec_module(B)
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps
W,H=1080,1350
f=B.f; nun=B.nun; wrap=B.wrap; ctext=B.ctext; card=B.card; put=B.put; pill=B.pill; mtext=B.mtext
noise=B.noise; paper=B.paper; kraft=B.kraft; wood=B.wood; check=B.check; logo=B.logo
S='/home/claude/i69/src/'; OUT='/home/claude/i69/out/'
LIB='/usr/share/fonts/truetype/liberation/'; DJ='/usr/share/fonts/truetype/dejavu/'
def lf(s,b=True): return ImageFont.truetype(LIB+('LiberationSans-Bold.ttf' if b else 'LiberationSans-Regular.ttf'),s)
def hand(s): return f(s,'Caveat.ttf')
def gochi(s): return f(s,'GochiHand-Regular.ttf')
def anton(s): return f(s,'Anton-Regular.ttf')
def bebas(s): return f(s,'BebasNeue-Regular.ttf')
def mark(s): return f(s,'PermanentMarker-Regular.ttf')
NAME='INGLÊS 6º AO 9º ANO'
SUB='593 páginas · 4 cadernos · BNCC · Gabarito · Editável'
C=dict(blue='#2F5BFF',pur='#7B2CFF',lime='#C6F432',pink='#FF3D8B',ora='#FF7A00',navy='#121640',cyan='#22C7F0',yel='#FFD23F',grn='#19B46B',red='#E53935',ink=(31,58,147))
YEARS=[('6º ANO','152 páginas',C['blue']),('7º ANO','147 páginas',C['grn']),('8º ANO','148 páginas',C['ora']),('9º ANO','146 páginas',C['pink'])]
_c={}
def page(n):
    if n not in _c: _c[n]=Image.open(S+'p/%02d.jpg'%n).convert('RGB')
    return _c[n]
def sheet(n): return page(n).crop((93,243,986,1506))
def inner(n): s=sheet(n); return s.crop((18,18,s.width-18,s.height-18))
CB=[(157,228,443,638),(637,228,923,638),(157,738,443,1148),(637,738,923,1148)]
def cover(i): return page(2).crop(CB[i])
def capa(): return Image.open(S+'capa-ingles-6-ao-9-ano-480.jpg').convert('RGB')
def img(name): return Image.open(S+name).convert('RGB')
def grad(c1,c2,horiz=False):
    a=Image.new('RGB',(W,H)); d=ImageDraw.Draw(a)
    c1=ImageOps.colorize if False else None
    p1=Image.new('RGB',(1,1),c1 if False else 0)
    return a
def vgrad(c1,c2):
    c1=Image.new('RGB',(1,1),c1).getpixel((0,0)); c2=Image.new('RGB',(1,1),c2).getpixel((0,0))
    g=Image.new('RGB',(1,H));
    for y in range(H):
        t=y/(H-1); g.putpixel((0,y),tuple(int(c1[k]+(c2[k]-c1[k])*t) for k in range(3)))
    return g.resize((W,H))
def logo_badge(im,pos='tr',m=22): B.logo_badge(im,pos,m)
def save(im,i,pos='tr'):
    logo_badge(im,pos); im.convert('RGB').save(OUT+'I69_%02d.jpg'%i,quality=92)
def cta(im,y,bg=None,fg='white',txt='VER DETALHES',fs=40):
    d=ImageDraw.Draw(im); return pill(d,W/2,y,txt,f(fs),bg or C['blue'],fg,padx=52,h=68)
def namebar(im,h=200,bg='white',fg=C['navy'],sub=SUB,subc='#555',ctabg=None,ctaf='white',line=None):
    d=ImageDraw.Draw(im); d.rectangle([0,H-h,W,H],fill=bg)
    if line: d.rectangle([0,H-h,W,H-h+8],fill=line)
    y=H-h+16
    mtext(d,(W/2,y+34),NAME,f(62),fg)
    mtext(d,(W/2,y+88),sub,nun(29,800),subc)
    pill(d,W/2,y+114,'VER DETALHES',f(36),ctabg or C['blue'],ctaf,padx=46,h=60)
def circle(d,cx,cy,rx,ry,col=C['red'],w=6,seed=0):
    random.seed(seed)
    for k in range(2):
        pts=[]
        for t in range(0,380,6):
            a=math.radians(t+random.uniform(-2,2)); jr=1+random.uniform(-.04,.04)
            pts.append((cx+rx*jr*math.cos(a)+k*3,cy+ry*jr*math.sin(a)-k*2))
        d.line(pts,fill=col,width=w-2*k,joint='curve')
def sticky(text,size=(330,300),col=(255,236,120),ang=4,fs=50,font=None,fill=(30,30,30)):
    st=Image.new('RGBA',(size[0]+40,size[1]+40),(0,0,0,0)); sh=Image.new('RGBA',st.size,(0,0,0,0))
    ImageDraw.Draw(sh).rectangle([24,28,size[0]+20,size[1]+24],fill=(0,0,0,110)); st.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    d=ImageDraw.Draw(st); d.rectangle([20,20,size[0]+20,size[1]+20],fill=col)
    font=font or hand(fs); lines=wrap(d,text,font,size[0]-40); lh=int(font.size*1.0)
    y=20+(size[1]-lh*len(lines))/2-4
    for ln in lines:
        w=d.textlength(ln,font=font); d.text((20+(size[0]-w)/2,y),ln,font=font,fill=fill); y+=lh
    return st.rotate(ang,expand=True,resample=Image.BICUBIC)
def filled14():
    s=sheet(14).copy(); d=ImageDraw.Draw(s); g=gochi(34); ink=C['ink']
    d.text((125,40),'Lucas Henrique',font=gochi(36),fill=ink); d.text((452,46),'6º B',font=gochi(34),fill=ink)
    ans=['swimming','volleyball','basketball','running','cycling','surfing','judo','tennis','table tennis']
    xs=[185,446,707]; ys=[494,667,840]
    for i,a in enumerate(ans):
        w=d.textlength(a,font=g); d.text((xs[i%3]-w/2,ys[i//3]),a,font=g,fill=ink,anchor='ls')
    for (x,y),a in zip([(140,1036),(378,1036),(615,1036),(140,1081),(378,1081),(615,1081)],['play','go','do','play','go','play']):
        d.text((x+2,y),a,font=gochi(28),fill=ink,anchor='ls')
    d.text((600,1120),'Excellent!',font=gochi(54),fill=C['red'])
    check(d,560,1110,40,C['red'],8)
    return s
