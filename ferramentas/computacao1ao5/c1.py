from eng import *
import eng,sys,json
NM='Computação 1º ao 5º Ano';NS='638 páginas · PDF + PowerPoint · BNCC'
def F(n,x,y,w,h,r=0,ex=''):return im(f'fg/{n}.png',x,y,w,h,r,ex)
def S(n,x,y,w,r=0,ex='box-shadow:0 12px 26px rgba(0,0,0,.32);'):return im(f'pg/{n:02d}.jpg',x,y,w,None,r,ex)
def C(n,x,y,w,h,top,sc=1.0,ox=0,ex='border-radius:14px;box-shadow:0 10px 22px rgba(0,0,0,.28);'):return cut(f'pg/{n:02d}',x,y,w,h,top,sc,ex,ox)
def card(x,y,w,h,bg='#fff',r=22,ex=''):return d(x,y,w,h,f'background:{bg};border-radius:{r}px;{ex}')
def chip(x,y,w,t,bg,fg,s=30,h=58,f='poppins'):return d(x,y,w,h,f'background:{bg};border-radius:{h//2}px')+tx(x+12,y,w-24,h,s,f,fg,t,wt=700)
def ft(bg,fg,cta,cfg,f='lilita-one',r=50,fs=None):
    Y=1170;fs=fs or 44
    return d(0,Y,1080,180,f'background:{bg}')+f'<div id=lg style="position:absolute;left:30px;top:{Y+32}px;width:190px;height:116px;background:#fff;border-radius:18px;display:flex;align-items:center;justify-content:center"><img src="logo.png" style="max-width:170px;max-height:100px"></div>'+tx(240,Y+24,540,76,fs,f,fg,NM,al='l',ex='white-space:nowrap;')+tx(240,Y+100,520,44,25,'poppins',fg,NS,al='l',wt=500,ex='white-space:nowrap;')+f'<div style="position:absolute;right:30px;top:{Y}px;height:180px;display:flex;align-items:center">'+btn(cta,cfg,'poppins' if f in('press-start-2p','vt323','silkscreen','orbitron') else f,27,ex=f'white-space:nowrap;border-radius:{r}px;padding:19px 24px 17px')+'</div>'
def arrow(x,y,s,k,c='#111',bg='#fff'):
    r={'r':0,'d':90,'l':180,'u':270}[k];return d(x,y,s,s,f'background:{bg};border-radius:{s//6}px;border:4px solid {c}')+f'<svg viewBox="0 0 100 100" style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;transform:rotate({r}deg)"><path d="M16 38H50V18L86 50L50 82V62H16Z" fill="{c}"/></svg>'
def win(x,y,w,h,t,bar='#2b50d8',body='#fff',fc='#fff',f='space-grotesk',r=18):
    return d(x,y,w,h,f'background:{body};border-radius:{r}px;box-shadow:0 18px 40px rgba(0,0,0,.35);overflow:hidden',d(0,0,w,64,f'background:{bar}'))+''.join(d(x+w-50-i*38,y+20,24,24,f'background:{c};border-radius:50%') for i,c in enumerate(['#ff5f57','#ffbd2e','#28c840']))+tx(x+24,y,w-180,64,29,f,fc,t,al='l',ex='white-space:nowrap;')
AN=['1º ano','2º ano','3º ano','4º ano','5º ano'];CO=['#e53935','#f57c00','#2e9e4f','#1e6fe0','#7b35d6'];CL=['#ffd4d2','#ffe2bf','#cdf2d6','#cfe2ff','#e5d5ff']
U=[['Organizar e classificar','Passo a passo','Programando o robô','A informação em toda parte','Códigos e símbolos','Conhecendo os aparelhos','Mouse, teclado e desenho','O que eu posso contar?'],
['Parecido e diferente','Repita!','O robô coletor','O que cada máquina entende','Hardware e software','Tecnologia no dia a dia','Escrever e desenhar na tela','Senhas e cuidados'],
['Verdadeiro ou falso','Repita até…','Dividir para resolver','Dado e informação','Listas e tabelas','Entrada e saída','Pesquisar e criar','Minhas pegadas na internet'],
['Batalha no tabuleiro','Fichas e cadastros','Repetição dentro de repetição','A língua do 0 e 1','Pixels, cores e letras','Criar uma apresentação','Dados e respeito','Verdade ou mentira?'],
['Listas, filas e pilhas','Mapas e redes','E, OU, NÃO','Se, então, senão','Por dentro do computador','Internet com olhar crítico','Inteligência artificial','Tecnologia, profissões e futuro']]
A={}
# 01 tabela periódica das 50 habilidades
H=[('EF01CO',7,0,'1º ano'),('EF02CO',6,1,'2º ano'),('EF03CO',9,2,'3º ano'),('EF04CO',8,3,'4º ano'),('EF05CO',11,4,'5º ano'),('EF15CO',9,5,'1º ao 5º')]
CC=CO+['#0b8c97'];h='';k=0
for pre,n,c,lab in H:
    for i in range(n):
        x=26+(k%10)*103;y=222+(k//10)*178;h+=card(x,y,99,172,CC[c],10)+tx(x+1,y+10,97,34,24,'space-grotesk','#fff',lab,wt=700)+tx(x+3,y+42,93,86,68,'archivo-black','#fff',f'{i+1:02d}')+tx(x+3,y+128,93,34,21,'space-grotesk','#fff',pre,wt=700);k+=1
A['01']=('#0c0f1f',tx(26,18,300,186,210,'archivo-black','#ffd93b','50')+tx(350,24,700,176,58,'archivo-black','#fff','habilidades da BNCC Computação. Todas neste material.',al='l',ex='line-height:1.04')+h+tx(26,1114,1028,50,31,'space-grotesk','#ffd93b','O guia mostra em quais páginas está cada uma')+ft('#ffd93b','#0c0f1f','#0c0f1f','#fff','archivo-black',fs=36))
# 02 638 em pixel
DG={'6':['01110','10000','10000','11110','10001','10001','01110'],'3':['11110','00001','00001','01110','00001','00001','11110'],'8':['01110','10001','10001','01110','10001','10001','01110']}
PC=['#ff2e74','#ff5a1f','#ffd400','#ff2e74','#e6006b']
h=''
for r in range(9):
    for c in range(19):
        on=0
        if 0<r<8:
            q,m=divmod(c-1,6)
            if 0<=c-1<17 and m<5:on=DG['638'[q]][r-1][m]=='1'
        h+=d(17+c*55,150+r*55,53,53,f'background:{["#ff3d81","#ffd400","#22d3ee"][min((c-1)//6,2)] if on else "#232845"};border-radius:{4 if on else 8}px{";box-shadow:0 0 0 1.5px "+["#ff3d81","#ffd400","#22d3ee"][min((c-1)//6,2)] if on else ""}')
A['02']=('#14172e',tx(30,18,1020,120,62,'titan-one','#fff','Cada quadradinho é um pixel.<br>Juntos, formam isto:',ex='line-height:1.05')+h+tx(30,652,560,230,72,'titan-one','#ffd400','páginas de Computação do 1º ao 5º ano',al='l',ex='line-height:1.05')+tx(30,888,540,130,36,'poppins','#fff','Pixel art, código binário, robôs e internet segura na mesma apostila',al='l',v='t',wt=600)+chip(30,1056,250,'50 BNCC','#ff2e74','#fff',34,72)+chip(296,1056,270,'40 aulas','#ffd400','#14172e',34,72)+card(590,664,466,486,'#fff',30)+im('fg/20.png',604,690,438,440)+ft('#ff2e74','#fff','#ffd400','#14172e','titan-one'))
# 03 escada
h=''
for i in range(5):
    HH=620+i*78;Y0=1170-HH;x=20+i*209
    h+=card(x,Y0,201,HH,CO[i],0)+d(x,Y0,201,14,'background:#fff')+tx(x+8,Y0+24,185,52,42,'krona-one','#fff',AN[i],ex='white-space:nowrap;')+tx(x+8,Y0+76,185,38,28,'poppins','#fff','113 páginas',wt=700)+tx(x+10,Y0+124,186,480,23.5,'poppins','#fff',''.join(f'<div style="margin-bottom:9px;line-height:1.12">• {t}</div>' for t in U[i]),al='l',v='t',wt=600)
A['03']=('#1a0f3c',tx(30,24,800,190,66,'krona-one','#fff','Da setinha ao jogo no Scratch',al='l',ex='line-height:1.12')+tx(30,226,500,130,36,'poppins','#ffd93b','638 páginas: 5 livros, guia, bônus e gabarito',al='l',v='t',wt=700)+im('fg/21.png',700,24,360,250,0,'')+h+ft('#ffd93b','#1a0f3c','#1a0f3c','#fff','poppins',fs=38))
A['03']=(A['03'][0],A['03'][1].replace('src="fg/21.png"','src="fg/21.png" data-x'))
# 04 editor de código
kw=lambda t,c:f'<span style="color:{c}">{t}</span>'
L=[kw('para','#ff79c6')+' ano '+kw('de','#ff79c6')+' 1 '+kw('até','#ff79c6')+' 5:',
'&nbsp;&nbsp;livro = '+kw('"56 folhas"','#f1fa8c'),
'&nbsp;&nbsp;unidades = '+kw('8','#bd93f9'),
'&nbsp;&nbsp;gabarito = '+kw('"com BNCC"','#f1fa8c'),
'&nbsp;',
'aulas_prontas = '+kw('40','#bd93f9'),
'habilidades = '+kw('50','#bd93f9'),
'cartoes = '+kw('72','#bd93f9'),
'desafios = '+kw('20','#bd93f9'),
'&nbsp;',
kw('se','#ff79c6')+' escola.computador == '+kw('0','#bd93f9')+':',
'&nbsp;&nbsp;usar('+kw('"versão no papel"','#f1fa8c')+')']
h=win(28,176,1024,760,'aula_de_computacao','#1b1d29','#282a36','#c9cbe0','jetbrains-mono')
for i,l in enumerate(L):h+=tx(48,258+i*54,50,54,30,'jetbrains-mono','#6272a4',str(i+1),al='r')+tx(120,258+i*54,900,54,38,'jetbrains-mono','#f8f8f2',l,al='l',ex='white-space:nowrap;')
A['04']=('linear-gradient(#5b2bd9,#9c3bf0)',tx(30,18,1020,146,62,'space-grotesk','#fff','O ano inteiro de Computação em 12 linhas',ex='line-height:1.06')+h+d(28,954,1024,198,'background:#0d0e14;border-radius:18px')+tx(56,964,480,50,30,'jetbrains-mono','#50fa7b','> executar',al='l')+tx(56,1010,400,136,136,'jetbrains-mono','#50fa7b','638',al='l')+tx(330,1016,700,124,46,'jetbrains-mono','#fff','páginas prontas<br>para imprimir',al='l')+ft('#0d0e14','#fff','#50fa7b','#0d0e14','space-grotesk'))
# 05 pulseiras BNCC
h=''
for r,b in enumerate(['1000010','1001110','1000011','1000011']):
    y=236+r*140;h+=d(60,y+56,830,8,'background:#8a5a2b')
    for i,q in enumerate(b):h+=d(78+i*114,y+6,106,106,f'border-radius:50%;background:{"radial-gradient(circle at 35% 30%,#7a4bd0,#2a0f66)" if q=="1" else "radial-gradient(circle at 35% 30%,#fff,#e7dcc6)"};border:4px solid #2a0f66')
    h+=card(908,y+4,120,112,'#fff',16,'border:5px dashed #2a0f66')+tx(908,y+4,120,112,76,'fredoka','#2a0f66','?')
TB=''
for i in range(14):
    x=30+(i%7)*146;y=806+(i//7)*138;TB+=card(x,y,140,130,'#fff',12)+tx(x+2,y+8,136,44,31,'space-grotesk','#2a0f66',format(65+i,'b'))+tx(x+2,y+48,136,78,66,'fredoka','#7a1fa2',chr(65+i))
A['05']=('#ffc93c',tx(30,18,1020,140,64,'fredoka','#2a0f66','Que sigla está escondida<br>nestas 4 pulseiras?',ex='line-height:1.04')+tx(30,158,1020,60,38,'fredoka','#7a1fa2','Conta escura = 1 &nbsp;&nbsp; Conta clara = 0')+h+TB+tx(40,1092,1000,70,37,'fredoka','#2a0f66','Atividade do 4º ano: a Pulseira do Meu Nome')+ft('#2a0f66','#fff','#ffc93c','#2a0f66','fredoka',fs=46))
# 06 selecione hardware
h=win(90,30,900,1000,'Teste rápido para a turma','#1769e0','#fff','#fff','poppins',10)+tx(120,108,840,56,36,'poppins','#111','Selecione todas as imagens de',al='l',wt=500)+tx(120,156,840,80,68,'poppins','#1769e0','HARDWARE',al='l')
for i,n in enumerate(['02_5','14_5','02_4','02_9','14_9','08_6','03_1','08_5','02_3']):
    x=120+(i%3)*282;y=250+(i//3)*254;h+=d(x,y,274,246,'background:#eaf1ff')+F(n,x+37,y+23,200,200)
    if i in(0,2):h+=d(x,y,274,246,'border:12px solid #1769e0')+d(x+14,y+14,58,58,'background:#1769e0;border-radius:50%')+f'<svg style="position:absolute;left:{x+26}px;top:{y+28}px" width=36 height=32><path d="M3 16L13 27L33 4" stroke="#fff" stroke-width=7 fill=none /></svg>'
A['06']=('#b9d4ff',h+tx(40,1044,1000,116,46,'poppins','#0b2f6b','Seu aluno acerta depois da unidade Hardware e Software, no 2º ano',wt=700,ex='line-height:1.12')+ft('#1769e0','#fff','#fff','#1769e0','poppins',10,fs=38))
# 07 carregando
B=[('Livros do 1º ao 5º ano','280 folhas','#ff5252'),('Gabaritos com BNCC','291 páginas','#ffb300'),('Guia do Professor','54 páginas','#00c853'),('Computador de Papel','13 folhas','#00b0ff'),('Habilidades da BNCC','50 de 50','#d500f9')]
h=''
for i,(a,b,c) in enumerate(B):
    y=250+i*150;h+=tx(50,y,620,56,40,'space-grotesk','#111',a,al='l')+tx(640,y,390,56,40,'space-grotesk','#111',b,al='r')+d(50,y+60,980,62,'background:#fff;border:6px solid #111;border-radius:12px')
    for j in range(24):h+=d(62+j*40,y+72,34,38,f'background:{c}')
A['07']=('#e9ecf5',tx(30,20,1020,100,74,'space-grotesk','#111','Carregando Computação…')+tx(30,118,1020,100,100,'space-grotesk','#d500f9','100%')+h+card(50,1010,980,140,'#111',16)+tx(70,1010,940,140,58,'space-grotesk','#fff','638 páginas prontas para usar')+ft('#d500f9','#fff','#fff','#111','space-grotesk',12))
# 08 erro
def w95(x,y,w,h,t,body=''):return d(x,y,w,h,'background:#c3c7cb;border:5px solid;border-color:#fff #404040 #404040 #fff;box-shadow:0 0 0 3px #000')+d(x+9,y+9,w-18,58,'background:#000a8c')+tx(x+22,y+9,w-110,58,36,'vt323','#fff',t,al='l')+d(x+w-62,y+17,42,42,'background:#c3c7cb;border:3px solid;border-color:#fff #404040 #404040 #fff')+tx(x+w-62,y+13,42,42,38,'vt323','#000','×')
def b95(x,y,w,t,h=84):return d(x,y,w,h,'background:#c3c7cb;border:5px solid;border-color:#fff #404040 #404040 #fff;box-shadow:0 0 0 3px #000')+tx(x+10,y,w-20,h,46,'vt323','#000',t)
A['08']=('#0a7f80',w95(40,40,1000,520,'Aviso')+d(84,150,150,150,'background:#e00000;border-radius:50%')+tx(84,146,150,150,130,'vt323','#fff','!')+tx(266,120,740,210,76,'vt323','#000','A aula de Computação não foi planejada.',al='l',ex='line-height:.95')+tx(84,330,900,80,48,'vt323','#000','E a BNCC Computação já vale para a sua turma.',al='l')+b95(84,440,420,'Improvisar')+b95(540,440,456,'Abrir as 40 aulas')+w95(110,600,930,530,'Guia do Professor: aula 1')+C(65,130,682,440,430,.13,1.0,0,'')+tx(592,682,430,130,128,'vt323','#000a8c','40',al='l')+tx(740,690,290,120,50,'vt323','#000','aulas de 50 minutos',al='l',ex='line-height:.95')+tx(592,820,430,290,46,'vt323','#000','O que dizer<br>O que fazer<br>Quantos minutos<br>Erros comuns<br>Como avaliar',al='l',ex='line-height:1.12')+ft('#000a8c','#fff','#c3c7cb','#000','vt323',4,fs=56))
# 09 placa BNCC por ano
h=''
for i,(a,n) in enumerate(zip(AN+['1º ao 5º'],[7,6,9,8,11,9])):
    y=224+i*112;h+=d(80,y+100,920,4,'background:rgba(255,255,255,.35)')+tx(90,y,420,100,58,'overpass','#fff',a,al='l')+tx(520,y,160,100,88,'overpass','#ffe14d',str(n))+tx(690,y,310,100,42,'overpass','#fff','habilidades',al='l')
A['09']=('linear-gradient(#7cc7ff,#dff3ff 70%,#6cc24a 70%)',d(250,900,40,270,'background:#7d8790')+d(790,900,40,270,'background:#7d8790')+card(36,26,1008,890,'#0b57a4',34,'border:10px solid #fff;box-shadow:0 14px 30px rgba(0,0,0,.35)')+tx(66,44,948,170,72,'overpass','#fff','BNCC Computação<br>por ano escolar',ex='line-height:1.06')+h+card(110,946,860,196,'#ffe14d',18,'border:8px solid #111')+tx(130,952,820,110,88,'overpass','#111','Total: 50')+tx(130,1056,820,72,42,'overpass','#111','todas trabalhadas em 638 páginas')+ft('#111','#fff','#ffe14d','#111','overpass'))
# 10 labirinto
g=132;X0=210;Y0=170;h=d(X0-8,Y0-8,5*g+16,5*g+16,'background:#0d5c3f;border-radius:12px')
W={(1,1),(3,1),(1,4),(3,3)}
for r in range(5):
    for c in range(5):h+=d(X0+c*g+2,Y0+r*g+2,g-4,g-4,f'background:{"#0d5c3f" if (r,c) in W else "#fff"};border-radius:8px')
h+=F('02_1',X0+16,Y0+4*g+10,g-32,g-20)+F('02_2',X0+3*g+16,Y0+10,g-32,g-20)
for i,(l,s) in enumerate([('A','ruururu'),('B','rruuuru'),('C','rrruulu')]):
    y=852+i*102;h+=d(70,y,90,90,'background:#ffde59;border-radius:50%')+tx(70,y,90,90,60,'lilita-one','#0d5c3f',l)
    for j,q in enumerate(s):h+=arrow(190+j*117,y,90,q,'#0d5c3f')
A['10']=('#2fd08c',tx(24,16,1032,136,64,'lilita-one','#06351f','Qual código leva o robô até a bateria?',ex='line-height:1.04')+h+ft('#06351f','#fff','#ffde59','#06351f','lilita-one'))
# 11 fluxograma
ln=lambda x,y,w,hh:d(x,y,w,hh,'background:#111')
A['11']=('#fff6e6',card(260,30,560,96,'#111',48)+tx(270,30,540,96,46,'poppins','#fff','Aula de Computação',wt=700)+ln(536,126,8,50)+f'<svg style="position:absolute;left:190px;top:170px" width=700 height=330><polygon points="350,6 694,165 350,324 6,165" fill="#ff7a00" stroke="#111" stroke-width=8 /></svg>'+tx(330,240,420,190,47,'poppins','#fff','Sua escola tem computador?',ex='line-height:1.06')+ln(80,331,112,8)+ln(80,331,8,190)+ln(888,331,112,8)+ln(992,331,8,190)+tx(60,262,130,66,50,'poppins','#0a8f4d','SIM')+tx(890,262,130,66,50,'poppins','#d3202f','NÃO')+C(42,34,520,490,410,.13,1.0,0,'border-radius:10px;border:6px solid #0a8f4d;')+C(58,556,520,490,410,.07,1.0,0,'border-radius:10px;border:6px solid #d3202f;')+tx(34,936,490,56,34,'poppins','#0a8f4d','Missão no computador')+tx(556,936,490,56,34,'poppins','#d3202f','Missão no papel')+ln(276,992,8,34)+ln(796,992,8,34)+card(60,1026,960,118,'#111',22)+tx(80,1026,920,118,50,'poppins','#fff','A aula acontece dos dois jeitos')+ft('#ff7a00','#111','#111','#fff','poppins',14,fs=38))
# 12 teclado de 40
h=d(14,250,1052,800,'background:#2b2f3a;border-radius:34px;box-shadow:0 20px 40px rgba(0,0,0,.4)')
for a in range(5):
    for u in range(8):
        x=30+u*128;y=268+a*128;h+=d(x,y,120,118,f'background:{CO[a]};border-radius:16px;border-bottom:10px solid rgba(0,0,0,.35)')+tx(x+5,y+4,110,100,21.5,'archivo-narrow','#fff',U[a][u],ex='line-height:1.08')
h+=d(30,912,248,118,'background:#e8ebf2;border-radius:16px;border-bottom:10px solid #b3b8c6')+tx(36,912,236,106,42,'archivo','#111','50 BNCC')+d(290,912,500,118,'background:#ffd93b;border-radius:16px;border-bottom:10px solid #c9a300')+tx(300,912,480,106,64,'archivo','#111','638 páginas')+d(802,912,248,118,'background:#e8ebf2;border-radius:16px;border-bottom:10px solid #b3b8c6')+tx(808,912,236,106,42,'archivo','#111','40 aulas')
A['12']=('#dfe5f2',tx(24,20,330,210,240,'archivo','#1e2230','40')+tx(370,30,690,190,66,'archivo','#1e2230','unidades, uma em cada tecla. 8 para cada ano.',al='l',ex='line-height:1.04')+h+''.join(chip(30+i*206,1070,196,AN[i],CO[i],'#fff',36,76) for i in range(5))+ft('#1e2230','#fff','#ffd93b','#1e2230','archivo',14,fs=37))
# 13 computador de papel
A['13']=('#ff5a36',tx(30,18,1020,150,68,'bagel-fat-one','#fff','Este computador não precisa de tomada',ex='line-height:1.03')+S(58,36,186,610,-2)+S(59,690,190,350,3)+card(676,700,376,130,'#fff',22)+tx(690,700,150,130,88,'bagel-fat-one','#ff5a36','72')+tx(846,700,196,130,36,'poppins','#111','cartões de comando',al='l',wt=700)+card(676,842,376,130,'#fff',22)+tx(690,842,150,130,88,'bagel-fat-one','#ff5a36','36')+tx(846,842,196,130,36,'poppins','#111','peças para a tela',al='l',wt=700)+card(676,984,376,130,'#fff',22)+tx(690,984,150,130,88,'bagel-fat-one','#ff5a36','20')+tx(846,984,196,130,36,'poppins','#111','desafios em 4 níveis',al='l',wt=700)+tx(36,1056,620,106,42,'poppins','#fff','Recorta, dobra e programa: o Computador de Papel',wt=700)+ft('#3b0d02','#fff','#ffd23f','#3b0d02','bagel-fat-one'))
# 14 erro de IA
h=''
for i,n in enumerate(['16_2','16_3','16_4','16_5','16_7','16_8','16_9','16_1']):
    x=24+(i%4)*260;y=226+(i//4)*324;h+=card(x,y,250,312,'#fff',18)+F(n,x+14,y+16,222,250)+tx(x+10,y+262,230,46,34,'syne','#5a00c8',str(i+1))
A['14']=('#5a00c8',tx(24,20,1032,186,82,'syne','#fff','5 destes 8 desenhos têm erro. Achou quais?',ex='line-height:1.04')+h+card(24,880,1032,272,'#c8ff3e',24)+tx(56,896,968,120,50,'syne','#2a0060','Assim o 4º ano aprende a desconfiar de imagem feita por IA',ex='line-height:1.08')+tx(56,1024,968,110,36,'poppins','#2a0060','A criança aprende sobre inteligência artificial no papel, sem abrir nenhum chat',wt=600)+ft('#2a0060','#fff','#c8ff3e','#2a0060','poppins',fs=38))
if __name__=='__main__':run({k:(b,h,'') for k,(b,h) in A.items()},'CP',sys.argv[1:])
