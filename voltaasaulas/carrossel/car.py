import sys,os
sys.path.insert(0,'/home/claude/n120')
from eng import FF,d,tx,im,btn,JS
from PIL import Image
import numpy as np
A='/home/claude/criativos-meta/voltaasaulas/amostra-p5/'
for n in '02 05 13 18 21 22 29 38 40 45 49 50 53 54 55 56 58 60 61'.split():
    Image.open(A+n+'.jpg').convert('RGB').crop((87,226,992,1507)).save(f'pg/{n}.jpg',quality=95)
Image.open(A+'53.jpg').convert('RGB').crop((128,462,951,1455)).save('pg/53g.jpg',quality=95)
SH='box-shadow:0 14px 30px rgba(0,0,0,.34);'
def pg(n,x,y,w,r):return im(f'pg/{n}.jpg',x,y,w,None,r,SH)
K=[ # nome, cor, cor escura, destaque(numero, texto), itens, paginas (n,x,y,w,rot)
('Sala Pronta','#EC3F86','#8F0F48',('9 folhas A4','viram 1 mural de 56 × 79 cm'),'Bem-vindos · Combinados · Rotina · Ajudante do Dia',[('05',40,392,400,-6),('18',640,392,400,6),('02',322,352,440,0)]),
('Alfabetização na Parede','#1E88E5','#0B3F78',('De A a Z','em letra de forma e cursiva'),'Alfabetos · Silabários · Palavra do Dia · Pontuação',[('22',40,392,400,-6),('29',640,392,400,6),('21',322,352,440,0)]),
('Matemática na Parede','#1FA35B','#0A5129',('De 1 a 100','números grandes e coloridos'),'Tabela até 100 · Tabuadas · Frações · Formas',[('49',40,392,400,-6),('45',640,392,400,6),('38',322,352,440,0)]),
('Organização','#F27A1A','#8A3B00',('10 modelos','de calendário, e capas de caderno'),'Calendários · Capas de caderno · Horário · Prisma',[('53g',40,392,400,-6),('55',640,392,400,6),('54',322,352,440,0)]),
('Primeira Semana','#7E3FC4','#3D1470',('1º ao 5º ano','diagnósticas prontas para imprimir'),'Diagnósticas · Tudo Sobre Mim · Crachás · Etiquetas',[('56',40,392,400,-6),('60',640,392,400,6),('58',322,352,440,0)]),
]
PY,PH=946,116
def pencil(i):
    # um lápis só, atravessando os 6 cartões
    b=lambda x,w:d(x,PY,w,PH,'background:linear-gradient(#FFE07A 0 24%,#FFC928 24% 72%,#E6A800 72%);box-shadow:0 12px 18px rgba(0,0,0,.28)')
    t=tx(60 if i else 270,PY+8,960 if i else 780,PH-14,50 if i else 46,'lilita-one','#3D1470','ATUALIZAÇÃO GARANTIDA ATÉ 2030','white-space:nowrap')
    if i==0:
        return b(236,844)+d(40,PY,110,PH,'background:linear-gradient(#FFA9C6,#F2709C);border-radius:34px 0 0 34px')+d(146,PY,94,PH,'background:repeating-linear-gradient(90deg,#CFD6DE 0 12px,#98A4B1 12px 18px)')+t
    if i<5:return b(0,1080)+t
    return b(0,250)+f'<svg style="position:absolute;left:0;top:0" width=1080 height=1350><polygon points="249,{PY} 400,{PY+PH/2} 249,{PY+PH}" fill="#F6D9A8"/><polygon points="352,{PY+39.5} 400,{PY+PH/2} 352,{PY+PH-39.5}" fill="#222"/><path d="M400 {PY+58} C 520 {PY+92}, 640 {PY+10}, 780 {PY+44} S 960 {PY+60}, 1020 {PY+14}" fill="none" stroke="#FFD63C" stroke-width="13" stroke-linecap="round"/></svg>'
def foot(dk,items):
    return d(0,1100,1080,250,f'background:{dk}')+tx(40,1116,1000,46,36,'poppins','#fff',items,wt=600)+tx(44,1184,620,72,60,'lilita-one','#FFD63C','COMBO VOLTA ÀS AULAS',al='l')+tx(44,1262,620,46,33,'poppins','#fff','5 kits · 747 páginas · 17 murais',al='l',wt=600)+f'<div style="position:absolute;right:40px;top:1176px;height:140px;display:flex;align-items:center">'+btn('#FFD63C',dk)+'</div>'
LG='<div id=lg style="position:absolute;right:26px;top:24px;background:#fff;border-radius:18px;padding:10px 14px;line-height:0;z-index:9"><img src="logo.png" style="height:74px"></div>'
C=[]
for i,(nm,c,dk,(a,b),it,ps) in enumerate(K):
    h=d(38,34,168,168,'background:#fff;border-radius:50%')+tx(38,40,168,44,30,'lilita-one',c,'KIT','margin-top:6px')+tx(38,72,168,126,120,'lilita-one',c,str(i+1))
    h+=tx(230,38,610,160,76,'lilita-one','#fff',nm,al='l')
    h+=tx(40,216,1000,82,76,'lilita-one','#5A2500' if i==3 else '#FFD63C',a)+tx(40,296,1000,48,37,'poppins','#fff',b,wt=600)
    h+=''.join(pg(*p) for p in ps)+pencil(i)+foot(dk,it)+LG
    C.append((c,h))
h=tx(40,150,1000,60,48,'poppins','#fff','Você compra agora e recebe',wt=600)+tx(40,210,1000,190,100,'lilita-one','#fff','atualização garantida até')
h+=tx(30,400,1020,520,480,'lilita-one','#FFD63C','2030','letter-spacing:-6px')
h+=pencil(5)+foot('#24083F','Os 5 kits juntos, mais os editáveis em PowerPoint')+LG
C.append(('#5B1FA0',h))
from playwright.sync_api import sync_playwright
os.makedirs('out',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport=dict(width=1080,height=1350))
    for i,(bg,h) in enumerate(C):
        open('_t.html','w').write(f'<meta charset=utf-8><style>{FF}*{{margin:0}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;background:{bg}}}</style>{h}')
        g.goto('file:///home/claude/vacar/_t.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(150)
        for m in g.evaluate(JS):print(i+1,m)
        g.screenshot(path=f'out/VAC01_cartao{i+1}.jpg',type='jpeg',quality=94)
W=Image.new('RGB',(6*540,675))
for i in range(6):W.paste(Image.open(f'out/VAC01_cartao{i+1}.jpg').resize((540,675),Image.LANCZOS),(i*540,0))
W.save('tira.jpg',quality=92)
V=Image.new('RGB',(1640,1366),'white')
for i in range(6):V.paste(Image.open(f'out/VAC01_cartao{i+1}.jpg').resize((536,670),Image.LANCZOS),(i%3*546+6,i//3*682+6))
V.save('previa.jpg',quality=92)
