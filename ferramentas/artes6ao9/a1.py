from eng import *
import eng,sys
C='/home/claude/a69/c/'
def im2(n,x,y,w,h,r=0,ex=''):return im('file://'+C+n,x,y,w,h,r,ex)
def ft(bg,fg,cta,cfg,f):
    Y=1170
    return d(0,Y,1080,180,f'background:{bg}')+f'<div id=lg style="position:absolute;left:30px;top:{Y+32}px;width:190px;height:116px;background:#fff;border-radius:18px;display:flex;align-items:center;justify-content:center"><img src="logo.png" style="max-width:170px;max-height:100px"></div>'+tx(240,Y+26,500,74,42 if f in('archivo-black','bowlby-one') else 50,f,fg,'Artes 6º ao 9º Ano',al='l',ex='white-space:nowrap;')+tx(240,Y+100,500,44,25,'poppins',fg,'536 páginas · PDF + PowerPoint · BNCC',al='l',wt=500,ex='white-space:nowrap;')+f'<div style="position:absolute;right:32px;top:{Y}px;height:180px;display:flex;align-items:center">'+btn(cta,cfg,f,29,ex='white-space:nowrap')+'</div>'
def chip(x,y,w,t,bg,fg,s=30,h=58,f='poppins'):return d(x,y,w,h,f'background:{bg};border-radius:{h//2}px')+tx(x+12,y,w-24,h,s,f,fg,t,wt=700)
def card(x,y,w,h,bg='#fff',r=22,ex=''):return d(x,y,w,h,f'background:{bg};border-radius:{r}px;{ex}')
AN=['6º ano','7º ano','8º ano','9º ano'];PG=[138,133,133,132];CO=['#1f77e0','#159a57','#7a3fd1','#f07a13'];CL=['#cfe4ff','#c6f0d6','#e2d3ff','#ffdfbd']
U=[['Ponto, linha e forma','Teoria das cores','Arte rupestre e Egito','Grécia e Roma','Desenho: luz e sombra','Som, ritmo e percussão','Dança e movimento','Teatro e improviso'],
['Arte indígena','Arte afro-brasileira','Barroco e Aleijadinho','Cordel e xilogravura','HQ, charge e cartum','Ritmos brasileiros','Danças populares','Circo, bonecos e máscaras'],
['Renascimento e perspectiva','Impressionismo','Cubismo e abstração','Semana de 1922','Retrato e figura humana','Do samba ao rap','Do balé à dança de rua','Figurino e cenário'],
['Arte contemporânea','Grafite e muralismo','Fotografia e cinema','Design e arte digital','Projeto autoral e portfólio','Trilha sonora','Criação de coreografia','Roteiro e mostra final']]
IC=[['02_7','03_2','04_1','05_2','09_6','06_7','07_1','08_1'],['16_1','18_3','20_2','22_9','25_6','26_9','28_8','30_1'],['32_2','34_5','37_6','38_4','40_6','42_3','44_7','46_2'],['48_1','50_1','52_1','54_5','55_6','57_7','59_6','61_1']]
def ic(a,u,x,y,w,h,r=0,ex=''):
    n=IC[a][u];p=n+'.png';return im2(p,x,y,w,h,r,ex)
A={}
# 01 escada
h=''
for i in range(4):
    H=560+i*150;Y0=1150-H;x=22+i*260
    h+=card(x,Y0,252,H+20,CL[i],0)+tx(x+10,Y0+10,232,56,46,'archivo-black',CO[i],AN[i])+tx(x+10,Y0+64,232,40,32,'archivo-black','#111',f'{PG[i]} páginas')+tx(x+16,Y0+116,226,430,27,'poppins','#111',''.join(f'<div style="margin-bottom:7px;line-height:1.1">• {t}</div>' for t in U[i]),al='l',v='t',wt=600)
    if i:h+=ic(i,[0,1,2,1][i],x+26,Y0+566,200,min(i*150+4,400) if i<3 else 210)
h+=ic(3,4,22+780+26,1150-1010+800,200,200)
A['01']=('#15103b',tx(30,24,740,150,84,'archivo-black','#ffd93b','536 páginas<br>de Arte',al='l',ex='line-height:1')+tx(30,186,480,150,40,'poppins','#fff','Do ponto e da linha à mostra final da turma',al='l',v='t',wt=700)+h+ft('#ffd93b','#15103b','#15103b','#fff','archivo-black'))
# 02 placa
h=''
for i in range(4):
    y=250+i*165;h+=card(70,y,940,146,'#0b5d3b',14,'border:5px solid #fff')+tx(100,y,300,146,66,'overpass','#fff',AN[i],al='l')+ic(i,[1,1,1,2][i],405,y+14,150,118)+tx(560,y,250,146,118,'overpass','#ffd93b',str(PG[i]))+tx(815,y,180,146,38,'overpass','#fff','páginas',al='l')
A['02']=('linear-gradient(#8fd0ff,#e9f7ff)',card(40,28,1000,900,'#0b5d3b',30,'border:9px solid #fff;box-shadow:0 14px 30px rgba(0,0,0,.35)')+tx(70,50,940,180,84,'overpass','#fff','Um caderno de Arte para cada ano',ex='line-height:1.02')+h+d(230,928,36,242,'background:#7d8790')+d(814,928,36,242,'background:#7d8790')+card(110,968,860,170,'#ffd93b',16,'border:7px solid #111')+tx(130,975,820,156,82,'overpass','#111','Total: 536 páginas')+ft('#111','#fff','#ffd93b','#111','overpass'))
# 03 linha do tempo
T=[('04_1','Arte rupestre','6º'),('04_9','Egito','6º'),('05_3','Grécia','6º'),('32_2','Renascimento','8º'),('20_1','Barroco','7º'),('34_5','Pós-impressionismo','8º'),('52_1','Cinema','9º'),('37_6','Cubismo','8º'),('38_6','Semana de 1922','8º'),('42_3','Do samba ao rap','8º'),('54_3','Arte digital','9º'),('51_6','Grafite','9º')]
h=''
for k,(n,t,a) in enumerate(T):
    r=k//3;c=k%3;x=40+c*340;y=196+r*236;q=CO[int(a[0])-6]
    h+=card(x,y,320,214,'#fff',18,f'border:7px solid {q}')+im2(n+'.png',x+20,y+14,280,134)+tx(x+10,y+148,300,52,29,'bricolage-grotesque','#2a1608',t+' · '+a)
A['03']=('#d9a066',tx(30,20,1020,160,82,'bricolage-grotesque','#3b1a08','Da parede da caverna<br>ao muro da cidade',ex='line-height:1')+d(200,300,680,14,'background:#3b1a08')+d(200,536,680,14,'background:#3b1a08')+d(200,772,680,14,'background:#3b1a08')+d(200,1008,680,14,'background:#3b1a08')+h+ft('#3b1a08','#fff','#ffb347','#3b1a08','bricolage-grotesque'))
# 04 mosaico 32
h=''
for a in range(4):
    for u in range(8):
        x=18+u*131;y=250+a*226;h+=card(x,y,126,216,CL[a],12)+ic(a,u,x+10,y+10,106,112)+tx(x+3,y+126,120,86,21.5,'archivo-narrow','#111',U[a][u],ex='line-height:1.05')
A['04']=('#fff',tx(20,18,340,220,205,'anton','#e6007e','32')+tx(370,26,690,196,80,'anton','#111','unidades prontas, 8 para cada ano',al='l',ex='line-height:1.08')+h+ft('#e6007e','#fff','#fff','#e6007e','anton'))
# passos
def passos(p,bg,tit,sub,fg,f,fb,cta,cfg,nb,ff=None):
    h=''
    for k in range(6):
        x=28+(k%3)*345;y=190+(k//3)*420
        h+=card(x,y,334,406,'#fff',20,'box-shadow:0 8px 18px rgba(0,0,0,.25)')+im2(f'{p}_{k+1}.'+('jpg' if p=='40' else 'png'),x+(8 if p=='40' else 30),y+(4 if p=='40' else 36),318 if p=='40' else 274,398 if p=='40' else 340)+d(x-6,y-10,72,72,f'background:{nb};border-radius:50%;border:5px solid #fff')+tx(x-6,y-10,72,72,42,f,'#fff',str(k+1))
    return (bg,tx(30,14,1020,160,76,f,fg,tit,ex='line-height:1.06')+h+tx(30,1042,1020,116,40,ff or f,fg,sub,ex='line-height:1.12')+ft(fb,'#fff',cta,cfg,ff or f))
A['05']=passos('09','#ffcc00','Começa com um círculo.<br>Termina assim.','Hachura e textura no caderno do 6º ano, um passo por vez','#111','paytone-one','#111','#ffcc00','#111','#e4002b')
A['06']=passos('40','#5a1a3a','“Professora, eu não sei desenhar rosto.”','6 passos do oval ao retrato, na unidade de Retrato e Figura Humana do 8º ano','#fff','dm-serif-display','#2f0a1d','#ffb7d2','#2f0a1d','#d42c6f')
A['07']=passos('51','#1a1a1f','A letra sai do papel','Grafite, muralismo e arte urbana no caderno do 9º ano','#35f2d0','rubik-wet-paint','#ff2e93','#35f2d0','#111','#ff2e93','paytone-one')
# 08 4 linguagens
L=[('Artes visuais',20,'34_1','#ff5a3c'),('Música',4,'42_7','#0077b6'),('Dança',4,'28_1','#f4a900'),('Teatro',4,'46_7','#6a2c91')]
h=''
for k,(t,n,i,c) in enumerate(L):
    x=(k%2)*540;y=180+(k//2)*495;h+=d(x,y,540,495,f'background:{c}')+tx(x+20,y+14,500,70,58,'titan-one','#fff',t)+card(x+110,y+96,320,240,'#fff',30)+im2(i+'.png',x+126,y+108,288,216)+tx(x+20,y+346,200,130,130,'titan-one','#fff',str(n),al='r')+tx(x+240,y+346,280,130,48,'titan-one','#fff','unidades',al='l')
A['08']=('#101010',tx(30,16,1020,150,70,'titan-one','#fff','Arte não é só desenho.<br>As 4 linguagens estão aqui.',ex='line-height:1.05')+h+ft('#101010','#fff','#ffd93b','#101010','paytone-one'))
# 09 materiais simples
M=[('13_6','Pau de chuva','6º'),('17_6','Trançado de papel','7º'),('27_6','Tambor de lata','7º'),('33_6','Câmara escura','8º'),('49_6','Móbile','9º'),('60_6','Teatro de sombras','9º')]
h=''
for k,(n,t,a) in enumerate(M):
    x=28+(k%3)*345;y=236+(k//3)*400;h+=card(x,y,334,386,'#fff',8,'box-shadow:0 8px 18px rgba(0,0,0,.3)')+im2(n+'.jpg',x+14,y+14,306,266)+tx(x+10,y+284,314,54,34,'fredoka','#2b1a0c',t)+tx(x+10,y+334,314,42,30,'fredoka',CO[int(a[0])-6],a+' ano')
A['09']=('#b9875a',tx(30,18,1020,204,86,'cabin-sketch','#fff','Papelão, lata e barbante viram aula de Arte',ex='line-height:1.02;text-shadow:0 3px 6px rgba(0,0,0,.35)')+h+tx(30,1046,1020,108,44,'fredoka','#fff','Cada construção vem com passo a passo ilustrado',ex='text-shadow:0 2px 5px rgba(0,0,0,.4)')+ft('#2b1a0c','#fff','#ffcf70','#2b1a0c','fredoka'))
# 10-13 por ano
def ano(a,bg,f,tit,bigs):
    h=''
    for u in range(8):
        x=28+(u%4)*258;y=300+(u//4)*400;h+=card(x,y,250,386,'#fff',18)+ic(a,u,x+15,y+20,220,226)+tx(x+8,y+254,234,122,32,f,CO[a],f'{U[a][u]}',ex='line-height:1.08')
    return (bg,tx(28,24,340,240,190,f,'#fff',str(PG[a]))+tx(384,20,670,176,70,f,'#fff',tit,al='l',ex='line-height:1.04')+tx(384,200,670,82,36,'poppins','#fff','páginas só do '+AN[a]+': 8 unidades, plano e gabarito',al='l',wt=600)+h+tx(28,1098,1024,66,38,'poppins','#fff',bigs,wt=700)+ft('#fff',CO[a],CO[a],'#fff',f))
A['10']=ano(0,CO[0],'baloo-2','Do primeiro ponto ao palco de teatro','6º ano: descobrindo as linguagens da Arte')
A['11']=ano(1,'#0c7a43','londrina-solid','O Brasil inteiro dentro do caderno de Arte','7º ano: arte e cultura brasileira')
A['12']=ano(2,'#5a27ad','abril-fatface','Os artistas que quebraram as regras','8º ano: arte que rompe regras')
A['13']=ano(3,'#d95f00','bowlby-one','Grafite, cinema e design na aula','9º ano: arte, tecnologia e sociedade')
# 14 carta
A['14']=('repeating-linear-gradient(#fffdf5 0 66px,#b9d3ea 66px 69px)',d(96,0,4,1170,'background:#e88')+tx(124,66,900,480,58,'caveat','#1a3f8f','Prof.,<br>chega de “desenho livre” porque<br>não deu tempo de planejar Arte.<br>Fizemos 536 páginas, do 6º ao 9º,<br>com prática, plano e gabarito.',al='l',v='t',ex='line-height:69px')+im2('70_1.png',760,420,280,20,0,'display:none')+im2('09_6.jpg',120,470,290,330,-4,'')+im2('51_6.jpg',410,470,320,330,3)+im2('55_6.jpg',735,490,300,290,-3)+im2('37_6.jpg',120,800,290,340,3)+im2('10_6.jpg',420,810,290,320,-2)+im2('12_6.jpg',745,800,280,340,2)+ft('#1a3f8f','#fff','#ffd93b','#1a3f8f','caveat-brush'))
# 15 checklist
CK=[('4','cadernos, um para cada ano'),('536','páginas para imprimir'),('32','unidades completas'),('35','habilidades de Arte da BNCC'),('32','planos de unidade'),('4','gabaritos comentados')]
h=''
for k,(n,t) in enumerate(CK):
    y=190+k*126;h+=card(36,y,1008,114,'#fff',16)+d(54,y+22,70,70,'background:#12b76a;border-radius:14px')+f'<svg style="position:absolute;left:66px;top:{y+36}px" width=46 height=42><path d="M4 22 L17 35 L42 6" stroke="#fff" stroke-width=9 fill=none stroke-linecap=round /></svg>'+tx(140,y,230,114,86,'archivo-black','#2b1d8f',n)+tx(385,y,640,114,42,'archivo','#111',t,al='l')
A['15']=('#b7b0ff',tx(30,18,1020,156,72,'archivo-black','#1c1260','Confira o que vem antes de planejar sozinha',ex='line-height:1.04')+h+im2('03_2.png',50,952,230,206)+im2('26_3.png',310,952,200,206)+im2('46_4.png',545,962,220,186)+im2('52_2.png',800,952,220,206)+ft('#1c1260','#fff','#ffd93b','#1c1260','archivo-black'))
# 16 enigma: 1 por ano gigante
h=''
for a,(n,t) in enumerate([('12_6','Vaso grego'),('19_6','Máscara africana'),('37_6','Retrato cubista'),('55_6','Tênis customizado')]):
    x=(a%2)*540;y=170+(a//2)*445;h+=d(x,y,540,445,f'background:{CL[a]}')+im2(n+'.jpg',x+130,y+12,280,340,0,'mix-blend-mode:multiply')+tx(x+16,y+356,508,78,38,'bricolage-grotesque','#111',f'{AN[a]}: {t}')
A['16']=('#0d0d0d',tx(30,14,1020,146,74,'syne','#fff','Qual destes a sua turma vai querer desenhar?',ex='line-height:1.02')+h+tx(30,1064,1020,100,44,'bricolage-grotesque','#ffd93b','Todos com desenho passo a passo no caderno')+ft('#ffd93b','#0d0d0d','#0d0d0d','#fff','bricolage-grotesque'))
if __name__=='__main__':run({k:(b,h,'') for k,(b,h) in A.items()},'AT',sys.argv[1:])
