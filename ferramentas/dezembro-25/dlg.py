from eng import *
import math
p=P('DESAFIOS&nbsp;DE&nbsp;LÓGICA&nbsp;1º&nbsp;AO&nbsp;5º&nbsp;ANO','481 desafios · 14 tipos · Com gabarito e BNCC');A={}
RB=['#e5263a','#ff8a1f','#1d9e75','#1f78e0','#7b4be0']
NV=['Iniciante','Explorador','Investigador','Detetive','Mestre']
T=[('Charadas e Enigmas',62),('Sequências',60),('Sudoku',48),('Desafio dos Palitos',44),('Maior ou Menor',38),('Pirâmides e Quadrados Mágicos',36),('Quem é Quem?',32),('Balanças',30),('Caminho dos Números',28),('Grade de Somas',28),('Pinte e Descubra',22),('Travessias',18),('Labirintos',18),('Desafio do Detetive',17)]
assert sum(q for _,q in T)==481
def stick(x1,y1,x2,y2,w):
    L=math.hypot(x2-x1,y2-y1);a=math.degrees(math.atan2(y2-y1,x2-x1))
    return f'<g transform="translate({x1} {y1}) rotate({a})"><rect x="0" y="{-w/2}" width="{L}" height="{w}" rx="{w*.2}" fill="#d9a55b" stroke="#8a5a20" stroke-width="{w*.09}"/><rect x="{w*.3}" y="{-w*.26}" width="{L-w}" height="{w*.16}" fill="#f3cf94"/><ellipse cx="{L-w*.1}" cy="0" rx="{w*.8}" ry="{w*.66}" fill="#c4161c"/><ellipse cx="{L-w*.3}" cy="{-w*.2}" rx="{w*.24}" ry="{w*.15}" fill="#ff7a70"/></g>'
SG={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcdfg'}
def digs(t,x,y,h,w,gp=.55,off=''):
    o='';s=h/2;W=s
    for ch in t:
        g=w*.75
        P2={'a':(x+g,y,x+W-g,y),'b':(x+W,y+g,x+W,y+s-g),'c':(x+W,y+s+g,x+W,y+2*s-g),'d':(x+W-g,y+2*s,x+g,y+2*s),'e':(x,y+2*s-g,x,y+s+g),'f':(x,y+s-g,x,y+g),'g':(x+g,y+s,x+W-g,y+s)}
        if ch=='+':
            o+=stick(x+g,y+s,x+W-g,y+s,w)+stick(x+W/2,y+s+W*.38,x+W/2,y+s-W*.38,w)
        elif ch=='-':o+=stick(x+g,y+s,x+W-g,y+s,w)
        elif ch=='=':o+=stick(x+g,y+s-w*1.2,x+W-g,y+s-w*1.2,w)+stick(x+g,y+s+w*1.2,x+W-g,y+s+w*1.2,w)
        else:o+=''.join(stick(*P2[k],w) for k in SG[ch])
        x+=W+W*gp
    return o
svg=lambda b,x=0,y=0,w=1080,h=1180:f'<svg style="position:absolute;left:{x}px;top:{y}px;filter:drop-shadow(0 8px 8px rgba(0,0,0,.28))" width="{w}" height="{h}" viewBox="{x} {y} {w} {h}">{b}</svg>'
# 51 481 em palitos
A[51]=('#ffd21f',tx(44,36,790,190,84,'lilita-one','#17142e','Conte os palitos.<br>Ou conte os desafios.',al='l')+svg(digs('4',95,330,480,40)+digs('8',415,330,480,40)+digs('1',595,330,480,40))+tx(40,860,1000,110,96,'lilita-one','#c4161c','desafios de lógica')+tx(40,980,1000,160,52,'baloo-2','#17142e','44 deles são feitos assim, com palitos.<br>Os outros 437 vêm em mais 13 tipos.')+p.foot('#17142e','#fff','#ffd21f','#17142e','lilita-one',1),logo('right:30px','top:54px',72))
# 52 nonograma 481
F={'4':['1001','1001','1001','1111','0001','0001','0001'],'8':['1111','1001','1001','1111','1001','1001','1111'],'1':['010','110','010','010','010','010','111']}
R7=['0'+F['4'][r]+'0'+F['8'][r]+'0'+F['1'][r]+'0' for r in range(7)];R7=['0'*15]+[(x+'0'*15)[:15] for x in R7]+['0'*15]
run_=lambda s:[len(k) for k in s.split('0') if k] or [0]
CS=54;gx=215;gy=430
A[52]=('#e8e3ff',tx(44,36,790,190,84,'rubik-mono-one','#4a1fb8','Pinte e<br>descubra',al='l')+d(40,255,1000,680,'background:#fff;border-radius:26px;box-shadow:0 18px 36px rgba(60,20,150,.3)')+''.join(d(gx+c*CS,gy+r*CS,CS+3,CS+3,f'border:3px solid #17142e;background:{"#4a1fb8" if R7[r][c]=="1" else "#fff"}') for r in range(9) for c in range(15))+''.join(tx(gx+c*CS,gy-160,CS,152,30,'poppins','#17142e','<br>'.join(map(str,run_(''.join(R7[r][c] for r in range(9))))),v='b',wt=700) for c in range(15))+''.join(tx(gx-170,gy+r*CS,158,CS,30,'poppins','#17142e','&nbsp;&nbsp;'.join(map(str,run_(R7[r]))),al='r',wt=700) for r in range(9))+tx(40,955,1000,200,56,'baloo-2','#4a1fb8','Os quadradinhos mostram quantos<br>desafios de lógica vêm prontos: <span style="background:#ffd21f;border-radius:12px;padding:0 14px;color:#17142e">481</span>','line-height:1.35')+p.foot('#4a1fb8','#fff','#ffd21f','#17142e','lilita-one',1),logo('right:30px','top:56px',72))
# 53 labirinto
def maze(n,m,seed):
    random.seed(seed);W={(r,c):set('NSEW') for r in range(n) for c in range(m)};st=[(0,0)];vis={(0,0)};par={}
    D={'N':(-1,0,'S'),'S':(1,0,'N'),'E':(0,1,'W'),'W':(0,-1,'E')}
    while st:
        r,c=st[-1];o=[(k,r+a,c+b,q) for k,(a,b,q) in D.items() if (r+a,c+b) in W and (r+a,c+b) not in vis]
        if not o:st.pop();continue
        k,a,b,q=random.choice(o);W[r,c].discard(k);W[a,b].discard(q);vis.add((a,b));par[a,b]=(r,c);st.append((a,b))
    return W,par
n,m=11,14;W,par=maze(n,m,5);S0=66;ox=78;oy=290
mz=''
for (r,c),w in W.items():
    x=ox+c*S0;y=oy+r*S0
    if 'N' in w and not(r==0 and c==0):mz+=f'M{x} {y}H{x+S0}'
    if 'W' in w:mz+=f'M{x} {y}V{y+S0}'
    if r==n-1 and 'S' in w and c!=m-1:mz+=f'M{x} {y+S0}H{x+S0}'
    if c==m-1 and 'E' in w:mz+=f'M{x+S0} {y}V{y+S0}'
q=(n-1,m-1);pt=[q]
while q in par:q=par[q];pt.append(q)
pt=pt[::-1];cut_=pt[:len(pt)*2//5]
ln=f'M{ox+S0/2} {oy-34}'+''.join(f'L{ox+c*S0+S0/2} {oy+r*S0+S0/2}' for r,c in cut_)
A[53]=('#0f8f7a',tx(44,34,790,190,82,'titan-one','#fff','“Já terminei, profe!”<br><span style="color:#ffe14d">Então ache a saída.</span>',al='l')+d(44,256,992,794,'background:#fff;border-radius:26px;box-shadow:0 18px 36px rgba(0,40,35,.4)')+f'<svg style="position:absolute;left:0;top:0" width="1080" height="1180"><path d="{mz}" stroke="#17142e" stroke-width="9" stroke-linecap="round" fill="none"/><path d="{ln}" stroke="#ff5a3c" stroke-width="15" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>'+tx(40,1066,1000,96,46,'baloo-2','#fff','481 desafios para quem acaba antes da turma')+p.foot('#ffe14d','#0a4a40','#0a4a40','#ffe14d','titan-one',1),logo('right:28px','top:52px',72))
# 54 ranking dos 14 tipos
CC=['#e5263a','#ff8a1f','#c98a00','#1d9e75','#0f9bb0','#1f78e0','#7b4be0']
A[54]=('#fff',tx(44,30,790,150,72,'archivo-black','#17142e','481 desafios,<br>14 jeitos de pensar',al='l')+''.join(tx(36,205+i*66,470,58,31,'baloo-2','#17142e',a,al='r')+d(520,207+i*66,int(b*7.2),54,f'background:{CC[i%7]};border-radius:0 27px 27px 0')+tx(520,209+i*66,int(b*7.2)-16,50,36,'archivo-black','#fff',str(b),al='r') for i,(a,b) in enumerate(T))+tx(40,1132,1000,40,28,'poppins','#444','quantidade de desafios de cada tipo',wt=500)+p.foot('#17142e','#fff','#ffd21f','#17142e','archivo-black',1),logo('right:30px','top:38px',68))
# 55 quadrado magico
G=[['8','?','4'],['1','5','9'],['6','7','2']]
A[55]=('#7a5230',d(24,24,1032,1132,'background:radial-gradient(circle at 40% 30%,#2f5d50,#19382e);box-shadow:inset 0 0 60px rgba(0,0,0,.55)')+tx(64,50,760,190,82,'cabin-sketch','#fff','Tudo tem que somar 15.<br><span style="color:#ffe14d">Que número falta?</span>',al='l')+''.join(d(210+c*220,275+r*220,212,212,'border:7px solid #fff;border-radius:14px;'+('background:rgba(255,225,77,.18);border-color:#ffe14d' if G[r][c]=='?' else ''))+tx(210+c*220,275+r*220,212,212,150,'cabin-sketch','#ffe14d' if G[r][c]=='?' else '#fff',G[r][c]) for r in range(3) for c in range(3))+tx(60,960,960,180,56,'baloo-2','#fff','Conta e raciocínio na mesma folha.<br>São 36 pirâmides e quadrados mágicos.')+p.foot('#ffe14d','#19382e','#19382e','#ffe14d','lilita-one',1),logo('right:56px','top:58px',68))
# 56 piramide de tijolos
def tij(x,y,t,q=False):return d(x,y,250,150,f'background:{"#ffd21f" if q else "#d9573b"};border:8px solid #7d2413;border-radius:14px;box-shadow:inset 0 -16px 0 rgba(0,0,0,.14)')+tx(x,y,250,146,110,'bowlby-one','#7d2413' if q else '#fff',t)
A[56]=('linear-gradient(#bfe6ff,#fff3d9)',tx(44,36,790,190,80,'bowlby-one','#7d2413','Dois tijolos somam<br>o de cima.',al='l')+tij(415,310,'?',1)+tij(285,470,'7')+tij(545,470,'?',1)+tij(155,630,'5')+tij(415,630,'2')+tij(675,630,'4')+d(0,785,1080,395,'background:#5fae4b')+tx(40,820,1000,100,66,'bowlby-one','#fff','Quem chega ao topo?')+tx(40,930,1000,220,50,'baloo-2','#fff','Começa com 3 tijolos no nível 1 e vai até<br>as pirâmides gigantes do nível 5.<br>A turma faz conta sem reclamar.')+p.foot('#7d2413','#fff','#ffd21f','#7d2413','bowlby-one',1),logo('right:28px','top:54px',72))
# 57 sudoku de figuras
def shp(k,x,y,s):
    c={'c':'#e5263a','q':'#1f78e0','t':'#1d9e75','e':'#ffb400'}[k]
    b={'c':'<circle cx="50" cy="50" r="38"/>','q':'<rect x="14" y="14" width="72" height="72" rx="8"/>','t':'<path d="M50 10L92 86H8Z" stroke-linejoin="round"/>','e':'<path d="M50 6L63 37L96 40L71 62L79 95L50 77L21 95L29 62L4 40L37 37Z" stroke-linejoin="round"/>'}[k]
    return f'<svg viewBox="0 0 100 100" style="position:absolute;left:{x}px;top:{y}px;width:{s}px" fill="{c}" stroke="#17142e" stroke-width="5">{b}</svg>'
SD=['ctqe','qetc','tcez','eqct'];SD[2]='tc?q'
A[57]=('#ffe0ec',tx(44,36,790,190,84,'fredoka','#17142e','Sudoku sem número.<br><span style="color:#d81b60">Falta uma figura!</span>',al='l')+d(170,262,740,740,'background:#fff;border:12px solid #17142e;border-radius:18px;box-shadow:0 20px 38px rgba(150,0,70,.25)')+''.join((shp(k,170+12+c*179+22,262+12+r*179+22,135) if k!='?' else tx(182+c*179,274+r*179,179,179,150,'fredoka','#d81b60','?','background:#fff2a8')) for r,row in enumerate(SD) for c,k in enumerate(row))+''.join(d(170+k*179+(9 if k==2 else 11),274,(10 if k==2 else 5),716,'background:#17142e')+d(182,262+k*179+(9 if k==2 else 11),716,(10 if k==2 else 5),'background:#17142e') for k in(1,2,3))+tx(40,1020,1000,140,48,'baloo-2','#17142e','Até quem ainda não lê já raciocina.<br>São 48 sudokus, do de figuras ao 9x9')+p.foot('#d81b60','#fff','#ffd21f','#17142e','fredoka',1),logo('right:30px','top:56px',72))
# 58 sudokus que crescem
A[58]=('#1f3fd1',tx(44,36,790,190,82,'righteous','#fff','O sudoku cresce<br>junto com o aluno',al='l')+''.join(im(f'sd{i+1}.jpg',x,y,w,None,0,'border:12px solid #ffd21f;border-radius:18px;'+SH)+tx(x2,y2,w2,h2,s,'righteous','#ffd21f',t,al=al) for i,(x,y,w,x2,y2,w2,h2,s,t,al) in enumerate([(44,262,270,372,262,480,150,56,'Nível 1<br>4 por 4, com figuras','l'),(335,440,330,730,440,310,170,56,'Nível 2<br>6 por 6','l'),(610,640,410,44,820,540,240,64,'Nível 4<br>9 por 9, com pares<br>e ímpares','l')]))+tx(40,1080,1000,80,50,'baloo-2','#fff','48 sudokus, todos com gabarito')+p.foot('#ffd21f','#14247a','#14247a','#ffd21f','righteous',1),logo('right:30px','top:54px',72))
# 59 lupa no mosaico
pgs=['04','05','07','08','09','10','11','13','14','15','16','18','21','23','24','25','26','27','28','29','30','31','32','33','35','37','38','40','41','42','43','46','48','51','57']
A[59]=('#ffb400',''.join(im(f'dlg{pgs[(r*7+c)%35]}.jpg',-20+c*160,-10+r*222,152,None,0,'filter:sepia(1) saturate(3.2) hue-rotate(-8deg) brightness(.97);opacity:.62') for r in range(6) for c in range(7))+d(0,0,1080,1180,'background:rgba(255,180,0,.38)')+d(230,300,620,620,'background:#fff;border:34px solid #17142e;border-radius:50%;box-shadow:0 24px 44px rgba(90,50,0,.5)')+d(790,830,90,330,'background:#17142e;border-radius:45px;transform:rotate(-40deg);transform-origin:top')+tx(270,370,540,250,220,'archivo-black','#e5263a','282')+tx(280,610,520,170,56,'archivo-black','#17142e','páginas de<br>desafios de lógica')+tx(40,40,770,170,76,'archivo-black','#fff','Olhe de perto.<br>Tem muita coisa aqui.','background:#17142e;border-radius:26px')+p.foot('#17142e','#fff','#ffb400','#17142e','archivo-black',1),logo('right:28px','top:80px',68))
# 60 elevador
A[60]=('linear-gradient(90deg,#8d97a5,#c9d1da 30%,#a7b0bc)',tx(44,36,790,190,84,'anton','#17142e','EM QUE ANDAR<br>A SUA TURMA ENTRA?',al='l')+d(90,255,900,895,'background:linear-gradient(120deg,#e9edf1,#b9c1cb);border:10px solid #6b7481;border-radius:34px;box-shadow:0 20px 40px rgba(0,0,0,.35)')+''.join(d(140,290+i*168,140,140,f'background:radial-gradient(circle at 40% 35%,#fff,{RB[4-i]} 75%);border:9px solid #4a515c;border-radius:50%;box-shadow:0 0 {40 if i==4 else 0}px {RB[4-i]}')+tx(140,290+i*168,140,140,86,'archivo-black','#17142e',str(5-i))+tx(320,290+i*168,640,78,58,'archivo-black','#17142e',NV[4-i],al='l')+tx(320,362+i*168,640,64,50,'poppins',RB[4-i],'★'*(5-i)+f'<span style="opacity:.25">{"★"*i}</span>',al='l') for i in range(5))+p.foot('#17142e','#fff','#ffd21f','#17142e','anton',1),logo('right:30px','top:56px',72))
# 61 tire 1 palito
A[61]=('#17324d',tx(44,36,790,190,86,'paytone-one','#fff','Esta conta está errada.<br><span style="color:#ffd21f">Tire só 1 palito.</span>',al='l')+d(44,290,992,420,'background:#f4ead6;border-radius:30px;box-shadow:0 20px 38px rgba(0,0,0,.4)')+svg(digs('8',90,385,230,24)+digs('+',275,385,230,24)+digs('2',450,385,230,24)+digs('=',640,385,230,24)+digs('6',830,385,230,24))+tx(40,745,1000,120,74,'paytone-one','#ffd21f','Conseguiu?')+tx(40,870,1000,280,56,'baloo-2','#fff','Os seus alunos vão querer mostrar<br>a resposta antes de você.<br>São 44 desafios só de palitos.')+p.foot('#ffd21f','#17324d','#17324d','#ffd21f','paytone-one',1),logo('right:28px','top:56px',72))
# 62 detetive 3D
A[62]=('#4a1c56',im('c_det.jpg',0,20,1080,1350)+tx(44,40,790,190,92,'alfa-slab-one','#ffd21f','Alguém comeu o<br>último pedaço do bolo.',al='l')+tx(44,245,960,140,50,'baloo-2','#fff','Ele vai ler as pistas, riscar os suspeitos<br>e achar o culpado. Sozinho.',al='l')+p.foot('#ffd21f','#2c0e35','#2c0e35','#ffd21f','lilita-one',1),logo('right:28px','top:52px',72))
# 63 balancas
EMJ='font-family:Noto Color Emoji;line-height:1;position:absolute;'
def bal(y,a,b):
    return f'<svg style="position:absolute;left:120px;top:{y}px" width="840" height="330"><path d="M420 40V290M330 300H510" stroke="#17142e" stroke-width="18" stroke-linecap="round"/><path d="M130 120L710 40" stroke="#17142e" stroke-width="16" stroke-linecap="round"/><path d="M130 120L60 230H200ZM710 40L640 150H780Z" fill="none" stroke="#17142e" stroke-width="8" stroke-linejoin="round"/><path d="M40 230H220Q200 280 130 280T40 230ZM620 150H800Q780 200 710 200T620 150Z" fill="#e5263a" stroke="#17142e" stroke-width="8"/></svg><div style="{EMJ}left:182px;top:{y+118}px;font-size:120px">{a}</div><div style="{EMJ}left:762px;top:{y+38}px;font-size:120px">{b}</div>'
A[63]=('#c9f2d9',tx(44,36,790,190,86,'sniglet','#0b4d33','Qual é a mais leve<br>das três?',al='l')+d(44,250,992,740,'background:#fff;border-radius:30px;box-shadow:0 18px 36px rgba(0,80,45,.25)')+bal(275,'🍉','🍍')+bal(625,'🍍','🍒')+tx(40,1010,1000,150,50,'baloo-2','#0b4d33','Olhar, comparar e concluir: 30 desafios<br>de balança, de frutas a equações')+p.foot('#0b4d33','#fff','#ffd21f','#0b4d33','lilita-one',1),logo('right:30px','top:56px',72))
# 64 charada
A[64]=('#ff5a3c',tx(44,36,790,100,60,'poppins','#fff','O que é, o que é?',al='l',wt=800)+tx(44,170,992,700,172,'anton','#fff','SOBE E DESCE,<br>MAS NÃO SAI<br>DO LUGAR?','line-height:1.3',al='l')+tx(290,890,500,80,58,'gochi-hand','#17142e','a escada','background:#ffd21f;border-radius:40px;transform:rotate(180deg)')+tx(40,1005,1000,150,50,'baloo-2','#fff','62 charadas e enigmas para abrir a aula<br>com a turma inteira pensando')+p.foot('#17142e','#fff','#ffd21f','#17142e','anton',1),logo('right:30px','top:40px',72))
# 65 quem e quem
def pes(x,y,e,t):return d(x,y,300,250,'background:#fff;border:7px solid #17142e;border-radius:34px')+f'<div style="{EMJ}left:{x}px;top:{y+24}px;width:300px;text-align:center;font-size:130px">{e}</div>'+tx(x+10,y+168,280,70,50,'baloo-2','#17142e',t)
A[65]=('#ffd6a0',tx(44,36,790,190,86,'londrina-solid','#7a2e00','Três crianças, três lanches.<br>De quem é a pizza?',al='l')+pes(44,260,'👧🏻','Maria')+pes(390,260,'👦🏿','Tom')+pes(736,260,'👧🏾','Eva')+pes(44,720,'🍕','pizza')+pes(390,720,'🍪','biscoito')+pes(736,720,'🎂','bolo')+d(44,535,992,160,'background:#17142e;border-radius:28px')+tx(70,543,940,144,54,'baloo-2','#fff','Pista 1: Tom trouxe bolo.<br>Pista 2: Eva não trouxe pizza.')+tx(40,990,1000,165,50,'baloo-2','#7a2e00','Lógica e interpretação de texto juntas:<br>32 desafios de Quem é Quem')+p.foot('#7a2e00','#fff','#ffd21f','#7a2e00','lilita-one',1),logo('right:30px','top:54px',72))
# 66 travessia
A[66]=('linear-gradient(#bfe9ff 0 260px,#7cc46b 260px 560px,#1f9bd8 560px 900px,#7cc46b 900px)',tx(44,36,790,190,86,'luckiest-guy','#0b2a55','O bote só aguenta 80 kg.<br>E agora?',al='l')+f'<svg style="position:absolute;left:0;top:560px" width="1080" height="340">'+''.join(f'<path d="M{-40+(k%2)*60} {50+k*80}'+''.join('q45 -36 90 0t90 0' for _ in range(7))+'" stroke="#8fd6f7" stroke-width="9" fill="none"/>' for k in range(4))+'<g transform="translate(0 -190)"><path d="M330 330H750L690 440H390Z" fill="#c8662a" stroke="#5a2a0a" stroke-width="10" stroke-linejoin="round"/><path d="M345 362H735" stroke="#5a2a0a" stroke-width="7"/><path d="M700 220L600 440" stroke="#8a5a20" stroke-width="16" stroke-linecap="round"/></g></svg>'+''.join(f'<div style="{EMJ}left:{x}px;top:{y}px;font-size:{s}px">{e}</div>'+tx(x-20,y+s+28,s+60,60,44,'baloo-2','#fff',t,'background:#0b2a55;border-radius:30px') for x,y,s,e,t in[(100,280,170,'👨🏽','80 kg'),(450,300,150,'👦🏽','40 kg'),(790,300,150,'👧🏽','40 kg')])+tx(40,925,1000,230,54,'baloo-2','#fff','Um pai, dois filhos e um rio no meio.<br>Os três precisam chegar ao outro lado.<br>18 travessias para resolver em grupo','text-shadow:0 3px 0 rgba(0,60,0,.45)')+p.foot('#0b2a55','#fff','#ffd21f','#0b2a55','luckiest-guy',1),logo('right:28px','top:56px',72))
# 67 jornal
A[67]=('#efe8d8',d(30,24,1020,1136,'background:#fbf7ec;box-shadow:0 14px 30px rgba(60,40,0,.3)')+tx(60,36,740,110,84,'playfair-display','#111','Diário da Sala',al='l',wt=900)+d(60,150,960,7,'background:#111')+d(60,162,960,3,'background:#111')+tx(60,180,960,290,98,'playfair-display','#111','Aluno termina antes e não faz bagunça',al='l',wt=900)+tx(60,480,960,60,36,'playfair-display','#a3161c','Testemunhas dizem que ele pediu mais um desafio',al='l',wt=700)+d(60,555,960,3,'background:#111')+im('lab.jpg',60,600,500,None,0,'border:6px solid #111')+tx(590,580,430,330,40,'playfair-display','#222','A professora entregou um labirinto, depois um sudoku, depois uma charada. O silêncio durou até o recreio.','line-height:1.3',al='l',v='t',wt=400)+d(590,925,430,200,'background:#111')+tx(600,930,410,190,60,'playfair-display','#ffd21f','481 desafios<br>de lógica',wt=900)+p.foot('#111','#fff','#ffd21f','#111','lilita-one',1),logo('right:62px','top:40px',70))
# 68 sequencia
A[68]=('#0c0c14',tx(44,36,790,190,88,'bungee','#fff','Qual é<br>o próximo?',al='l')+''.join((lambda r,c,t,co:d(44+c*252,280+r*260,236,236,f'border:9px solid {co};border-radius:40px;box-shadow:0 0 30px {co}88,inset 0 0 26px {co}44')+tx(44+c*252,280+r*260,236,236,140,'bungee',co,t))(i//4,i%4,t,co) for i,(t,co) in enumerate(zip(['1','1','2','3','5','8','?','?'],['#39ff9c','#39ff9c','#37d7ff','#37d7ff','#b98bff','#b98bff','#ffe14d','#ffe14d'])))+tx(40,830,1000,130,68,'bungee','#ffe14d','Some os dois últimos...')+tx(40,965,1000,185,54,'baloo-2','#fff','60 sequências: figuras, cores, números.<br>Uma por dia já muda o começo da aula.')+p.foot('#ffe14d','#0c0c14','#0c0c14','#ffe14d','bungee',1),logo('right:30px','top:52px',74))
# 69 foto criancas
A[69]=('#cfe3d2',im('c_kids.jpg',0,-30,1080,1350)+tx(44,40,790,200,96,'lilita-one','#0b4d33','Silêncio total.<br><span style="color:#d9441f">E ninguém está de castigo.</span>',al='l')+tx(44,255,980,130,54,'baloo-2','#0b4d33','Eles só querem achar a resposta<br>antes do grupo do lado.',al='l')+p.foot('#0b4d33','#fff','#ffd21f','#0b4d33','lilita-one',1),logo('right:28px','top:54px',72))
# 70 tela de videogame
A[70]=('#1a1147',d(0,0,1080,1180,'background:repeating-linear-gradient(0deg,rgba(255,255,255,.035) 0 3px,transparent 3px 7px)')+tx(44,40,790,190,110,'vt323','#ffe14d','ESCOLHA A SUA FASE','text-shadow:5px 5px 0 #e5263a',al='l')+''.join(d(60,270+i*140,960,118,f'background:{RB[i]};box-shadow:0 10px 0 rgba(0,0,0,.45),inset 0 8px 0 rgba(255,255,255,.28)')+tx(90,272+i*140,560,114,80,'vt323','#fff',f'{i+1}. {NV[i].upper()}',al='l')+tx(640,272+i*140,350,114,56,'poppins','#ffe14d','★'*(i+1)+f'<span style="opacity:.45;color:#fff">{"★"*(4-i)}</span>',al='r') for i in range(5))+tx(40,985,1000,90,84,'vt323','#39ff9c','481 DESAFIOS · 14 TIPOS DE JOGO')+tx(40,1080,1000,80,44,'baloo-2','#fff','Sem tela, sem internet: só lápis e papel')+p.foot('#ffe14d','#1a1147','#1a1147','#ffe14d','lilita-one',1),logo('right:30px','top:58px',74))
if __name__=='__main__':run(A,'DL',[int(x) for x in sys.argv[1:]])
