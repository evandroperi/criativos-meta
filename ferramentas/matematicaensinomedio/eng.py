import os,sys,random,math
FD='/home/claude/mem/fonts/node_modules/@fontsource'
FN={}
for f in sorted(os.listdir(FD)):
    w=[x.split('-')[-2] for x in os.listdir(f'{FD}/{f}/files') if x.startswith(f'{f}-latin-') and x.endswith('normal.woff2')]
    FN[f]=sorted(set(w),key=int)
FF=''
for f,ws in FN.items():
    for w in ws:
        for s in('latin','latin-ext'):
            p=f'{FD}/{f}/files/{f}-{s}-{w}-normal.woff2'
            if os.path.exists(p):FF+=f"@font-face{{font-family:'{f}';font-weight:{w};src:url('file://{p}');{'unicode-range:U+0100-02AF,U+1E00-1EFF;' if s=='latin-ext' else ''}}}\n"
def d(x,y,w,h,ex='',t=''):return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;box-sizing:border-box;{ex}">{t}</div>'
def tx(x,y,w,h,s,f,c,t,ex='',al='c',v='c',wt=None):
    j={'c':'center','l':'flex-start','r':'flex-end'}[al];a={'c':'center','t':'flex-start','b':'flex-end'}[v];ta={'c':'center','l':'left','r':'right'}[al]
    wt=wt or max(FN[f],key=int)
    return f'<div class=tx style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;display:flex;align-items:{a};justify-content:{j};text-align:{ta};font-family:\'{f}\';font-weight:{wt};font-size:{s}px;color:{c};line-height:1.06;{ex}"><div class=in>{t}</div></div>'
def im(n,x,y,w,h=None,r=0,ex='',fit='contain'):
    return f'<img src="{n}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;{f"height:{h}px;object-fit:{fit};" if h else ""}transform:rotate({r}deg);{ex}">'
SH='box-shadow:0 16px 34px rgba(0,0,0,.36);'
def pg(n,x,y,w,r=0,ex=SH):return im(n+'.jpg',x,y,w,None,r,ex)
def cut(n,x,y,w,h,top,sc=1.0,ex='',ox=0):
    # janela da folha: mostra a partir de top (fração), escala sc
    return d(x,y,w,h,'overflow:hidden;background:#fff;'+ex,f'<img src="{n}.jpg" style="position:absolute;left:{ox}px;width:{w*sc}px;top:{-top*w*sc*1.41}px">')
def logo(x='right:26px',y='top:22px',h=56):return f'<div id=lg style="position:absolute;{x};{y};background:#fff;border-radius:16px;padding:8px 12px;z-index:9;line-height:0;box-shadow:0 3px 10px rgba(0,0,0,.14)"><img src="logo.png" style="height:{h}px"></div>'
def btn(bg,c,f='lilita-one',s=34,t='VER DETALHES',ex=''):return f'<div style="background:{bg};color:{c};font-family:\'{f}\';font-weight:{max(FN[f],key=int)};font-size:{s}px;line-height:1;padding:19px 30px 17px;border-radius:50px;white-space:nowrap;text-align:center;{ex}">{t}</div>'
class P:
    def __init__(s,name,sub):s.name=name;s.sub=sub;s.short='532 páginas · PDF + PowerPoint · gabarito BNCC'
    def foot(s,bg,fg,cta,cfg,f='lilita-one',k=1,h=180,sub=None,nm=None):
        nm=nm or s.name;sub=sub or (s.sub if k==2 else s.short);Y=1350-h
        if k==1: # barra: nome à esquerda, botão à direita
            return d(0,Y,1080,h,f'background:{bg};z-index:5')+f'<div style="position:absolute;z-index:6;left:0;top:0">'+tx(44,Y+24,600,h-92,54,f,fg,nm,'white-space:nowrap' if len(nm)<=30 else '',al='l')+tx(44,Y+h-62,650,40,27,'poppins',fg,sub,al='l',wt=500)+'</div>'+f'<div style="position:absolute;right:40px;top:{Y}px;height:{h}px;display:flex;align-items:center;z-index:7">'+btn(cta,cfg,f)+'</div>'
        if k==2: # centrado: nome em cima, botão embaixo
            return d(0,Y,1080,h,f'background:{bg};z-index:5')+f'<div style="position:absolute;z-index:6;left:0;top:0">'+tx(40,Y+10,1000,58,50,f,fg,nm)+tx(40,Y+74,1000,34,25,'poppins',fg,sub,wt=500)+'</div>'+f'<div style="position:absolute;left:0;width:1080px;top:{Y+h-64}px;display:flex;justify-content:center;z-index:7">'+btn(cta,cfg,f,28,ex='padding:13px 34px 11px')+'</div>'
        if k==3: # cartão flutuante
            return d(36,Y+4,1008,h-30,f'background:{bg};border-radius:34px;z-index:5;box-shadow:0 12px 30px rgba(0,0,0,.3)')+f'<div style="position:absolute;z-index:6;left:0;top:0">'+tx(72,Y+18,600,h-104,48,f,fg,nm,al='l')+tx(72,Y+h-82,600,36,25,'poppins',fg,sub,al='l',wt=500)+'</div>'+f'<div style="position:absolute;right:64px;top:{Y+4}px;height:{h-30}px;display:flex;align-items:center;z-index:7">'+btn(cta,cfg,f,31)+'</div>'
JS='''()=>{const o=[];const L=document.getElementById('lg').getBoundingClientRect();
document.querySelectorAll('.tx').forEach(e=>{const n=e.firstChild;let s=parseFloat(getComputedStyle(e).fontSize),s0=s;const W=e.clientWidth,H=e.clientHeight;
while((n.scrollWidth>W+1||n.offsetWidth>W+1||n.offsetHeight>H+1)&&s>14){s-=1;e.style.fontSize=s+'px'}
if(s<s0*0.72)o.push('encolheu '+s0+'>'+s+': '+n.innerText.slice(0,30));if(s<=20)o.push('MIUDO '+s+': '+n.innerText.slice(0,30));
const r=document.createRange();r.selectNodeContents(n);for(const q of r.getClientRects()){if(q.width<2)continue;if(q.left<8||q.right>1072||q.top<4||q.bottom>1346)o.push('FORA: '+n.innerText.slice(0,30)+' '+[q.left,q.right,q.top,q.bottom].map(Math.round));
if(q.left<L.right&&q.right>L.left&&q.top<L.bottom&&q.bottom>L.top){o.push('LOGO sobre: '+n.innerText.slice(0,30));break}}});return o}'''
def run(A,pre,sel):
    from playwright.sync_api import sync_playwright
    os.makedirs('out',exist_ok=True)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport=dict(width=1080,height=1350))
        for i,(bg,h,lg) in A.items():
            if sel and i not in sel:continue
            open(f'w/_{pre}{i}.html','w').write(f'<meta charset=utf-8><base href="file:///home/claude/mem/"><style>{FF}*{{margin:0}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;background:{bg}}}b{{font-weight:inherit}}</style>{h}{lg}')
            g.goto(f'file:///home/claude/mem/w/_{pre}{i}.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(120);o=g.evaluate(JS)
            g.screenshot(path=f'out/{pre}{i}.jpg',type='jpeg',quality=93)
            for m in o:print(pre,i,m)
    sheet([f'out/{pre}{i}.jpg' for i in A if not sel or i in sel],pre)
def sheet(l,pre):
    from PIL import Image,ImageDraw
    for k in range(0,len(l),10):
        q=l[k:k+10];W=Image.new('RGB',(5*400,((len(q)+4)//5)*500),'white')
        for j,p in enumerate(q):m=Image.open(p);m=m.resize((392,490),Image.LANCZOS);W.paste(m,(j%5*400+4,j//5*500+5))
        W.save(f'v_{pre}{k//10}.jpg',quality=90)
# checagem de glifos
from fontTools.ttLib import TTFont as _T
_C={}
def _cm(f):
    if f not in _C:
        s=set()
        for q in os.listdir(f'{FD}/{f}/files'):
            if (q.startswith(f'{f}-latin-') ) and q.endswith('normal.woff2'):s|=set(_T(f'{FD}/{f}/files/{q}').getBestCmap())
        _C[f]=s
    return _C[f]
_tx=tx
def tx(x,y,w,h,s,f,c,t,*a,**k):
    import re;t=str(t)
    m={q for q in re.sub(r'<[^>]+>|&nbsp;','',t) if ord(q)>32 and ord(q) not in _cm(f)}
    if m:print('SEM GLIFO',f,m,t[:30])
    return _tx(x,y,w,h,s,f,c,t,*a,**k)
