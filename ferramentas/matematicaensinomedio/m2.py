from base import *
import sys
# 21 fractais
def sier(x,y,s,n,c):
    if n==0:return f'<path d="M{x:.1f} {y:.1f} L{x+s/2:.1f} {y-s*.866:.1f} L{x+s:.1f} {y:.1f}Z" fill="{c(x,y)}"/>'
    s2=s/2;return sier(x,y,s2,n-1,c)+sier(x+s2,y,s2,n-1,c)+sier(x+s2/2,y-s2*.866,s2,n-1,c)
pal=['#ff2e63','#ff7a00','#ffd500','#19d3a2','#00a8ff','#8a4dff']
h=S(sier(-200,1240,1480,6,lambda x,y:pal[int(y/215)%6]))+box(30,20,1020,126,'#ff2e63',30,'z-index:1')+tx(50,24,980,118,92,'rubik','#fff','Um desenho sem fim','z-index:2;white-space:nowrap')+pg(36,110,172,860,0)
add(21,'#12062e',h,foot('#ffd500','#12062e','#12062e','#ffd500','rubik',sub='Movimentos e mapas · 516 páginas · BNCC',fs=40))
# 22 pascal
def hexa(x,y,r,c):return '<path d="M'+' L'.join(f'{x+r*math.sin(k*math.pi/3):.1f} {y-r*math.cos(k*math.pi/3):.1f}' for k in range(6))+f'Z" fill="{c}"/>'
g='';n='';C=math.comb
for i in range(5):
    for k in range(i+1):
        x=280+(k-i/2)*88;y=62+i*76;g+=hexa(x,y,48,pal[i]);n+=tx(int(x-44),int(y-34),88,68,46,'baloo-2','#fff' if i!=2 else '#222',C(i,k))
h=S(g)+n+tx(540,40,510,330,86,'baloo-2','#17206b','Cada número é a soma dos <span style="color:#ff2e63">dois de cima</span>','line-height:.98','l')+pg(46,70,424,940,0,z=2)
add(22,'linear-gradient(180deg,#aef3ff,#e9d5ff)',h,foot('#17206b','#fff','#ff2e63','#fff','baloo-2',sub='Análise combinatória · 516 páginas · BNCC',fs=46))
# 23 gráficos que enganam
h=tx(36,26,1010,196,90,'erica-one','#fff','Mesmos dados.<br><span style="color:#fff200">Manchetes opostas.</span>','line-height:1.06')+win(19,24,244,1032,980,1160,50,168,'border-radius:24px;'+SHD)
add(23,'linear-gradient(135deg,#ff0a54,#7209b7)',h,foot('#fff200','#3a0050','#3a0050','#fff200','erica-one',sub='Pesquisa e gráficos · 516 páginas · BNCC',fs=40))
# 24 imposto (balão)
h=box(30,28,1020,262,'#fff',54)+S('<path d="M170 280 L130 372 L270 280Z" fill="#fff"/>')+tx(64,40,952,238,74,'playpen-sans','#14532d','“Se eu ganhar aumento, vou mudar de faixa e receber menos!”','line-height:1.08;z-index:3')+pg(22,190,330,860,2)+tx(6,440,184,130,62,'playpen-sans','#fff','Será?','transform:rotate(-8deg);z-index:4')
add(24,'linear-gradient(160deg,#00c853,#00796b)',h,foot('#fff','#14532d','#ff6d00','#fff','playpen-sans',2,sub='Função por partes · 516 páginas · BNCC',fs=38))
# 25 resgate no mar / radar
h=S(''.join(f'<circle cx="540" cy="620" r="{r}" fill="none" stroke="#7df9ff" stroke-width="6" opacity="{.75-r/1600}"/>' for r in range(120,1100,130))+pth('M540 620 L1080 120','#7df9ff',8))+tx(36,26,1010,200,88,'michroma' if 'michroma' in FN else 'kanit','#fff','3 antenas. 1 barco.<br><span style="color:#ffe14d">Onde ele está?</span>','line-height:1.06')+pg(58,70,250,940,-1.5)
add(25,'linear-gradient(180deg,#0353a4,#00b4a0)',h,foot('#ff5400','#fff','#fff','#ff5400','kanit',sub='Geometria analítica · 516 páginas · BNCC',fs=46))
# 26 famílias de funções
h=tx(36,20,1010,190,86,'calistoga','#5b0e7a','As 6 famílias de funções<br>numa página só','line-height:1.06')+win(61,26,226,1028,990,1165,45,206,'border-radius:26px;'+SHD)
add(26,'linear-gradient(135deg,#ffcf33,#ff7ac6)',h,foot('#5b0e7a','#fff','#ffcf33','#5b0e7a','calistoga',sub='Funções · 516 páginas · PDF e PowerPoint',fs=44))
# 27 copos
def copo(x,p,l,c):return f'<path d="{l}" transform="translate({x} 0)" fill="{c}"/>'+pth(p,'#fff',10,ex=f'transform="translate({x} 0)"')
h=S(copo(110,'M0 236 L20 420 H160 L180 236','M8 310 L20 420 H160 L172 310Z','#ffe14d')+copo(450,'M0 236 L60 420 H120 L180 236','M24 310 L60 420 H120 L156 310Z','#ff4f81')+copo(790,'M60 236 L0 420 H180 L120 236','M36 310 L0 420 H180 L144 310Z','#7dff8a'))+tx(30,20,1020,190,84,'mochiy-pop-one','#fff','Que gráfico é<br>o meu copo?','line-height:1.05')+pg(6,90,452,900,0)
add(27,'linear-gradient(180deg,#00a6fb,#5a31f4)',h,foot('#1b0f5c','#fff','#7dff8a','#1b0f5c','mochiy-pop-one',sub='O que é função · 516 páginas · BNCC',fs=34))
# 28 parábola no jogo
h=S(pth('M-20 620 Q420 -120 930 330','#111',10,ex='stroke-dasharray="4 30"'))+tx(36,30,1010,96,82,'rowdies','#111','A cesta é uma <span style="color:#d90429">parábola</span>','white-space:nowrap')+pg(7,-60,250,640,-4,z=1)+pg(8,400,170,720,3,z=2)
add(28,'linear-gradient(160deg,#ffe600,#ff9500)',h,foot('#d90429','#fff','#ffe600','#111','rowdies',sub='Função quadrática · 516 páginas · BNCC',fs=40))
# 29 cone de sorvete
h=S('<path d="M60 250 L175 620 L290 250Z" fill="#e8a04c"/>'+pth('M90 350 L230 440 M75 270 L255 400 M260 350 L120 440 M275 270 L95 400','#b87424',6)+'<circle cx="175" cy="190" r="125" fill="#ff5fa2"/><circle cx="135" cy="150" r="26" fill="#ff9cc7"/><circle cx="60" cy="700" r="0"/>')+tx(330,24,720,220,88,'sansita-swashed','#7a0046','Quanto sorvete cabe<br>nesta casquinha?','line-height:1.04','l')+pg(38,270,280,830,2)
add(29,'linear-gradient(160deg,#8ff5dc,#ffd1e6)',h,foot('#7a0046','#fff','#8ff5dc','#7a0046','sansita-swashed',sub='Geometria espacial · 516 páginas · BNCC',fs=46))
# 30 um mês no azul
h=tx(30,14,1020,150,140,'sigmar-one','#ffe14d','R$ 1.000','white-space:nowrap;text-shadow:0 7px 0 #001b6b')+tx(30,164,1020,60,48,'poppins','#fff','para a turma chegar ao fim do mês')+pg(63,60,240,960,0)
add(30,'linear-gradient(180deg,#0a4dff,#00b3ff)',h,foot('#001b6b','#fff','#ffe14d','#001b6b','sigmar-one',sub='Matemática financeira · 516 páginas · BNCC',fs=34))
# 31 cartões
h=tx(24,-6,560,250,230,'lexend','#fff','192','letter-spacing:-10px')+tx(590,40,460,160,62,'lexend','#2b0057','cartões de estudo','','l')+pg(51,30,236,1020,0)
add(31,'linear-gradient(135deg,#ff5400,#ffbd00)',h,foot('#2b0057','#fff','#ffbd00','#2b0057','lexend',sub='8 em cada unidade · 516 páginas · BNCC',fs=38))
# 32 cartão gigante
h=d(40,30,1000,330,'background:#fff;border-radius:34px;transform:rotate(-2deg);box-shadow:0 20px 40px rgba(0,0,0,.3)')+tx(80,40,920,310,104,'outfit','#5a00c8','SAC e Price: qual é a diferença?','transform:rotate(-2deg)')+d(40,374,1000,250,'background:#ffe600;border-radius:34px;transform:rotate(1.5deg);box-shadow:0 20px 40px rgba(0,0,0,.3)')+tx(80,382,920,234,70,'outfit','#2b0057','SAC: amortização igual.<br>Price: parcela igual.','transform:rotate(1.5deg)')+win(51,40,650,1000,570,1115,43,232,'border-radius:28px 28px 0 0;'+SHD,2)
add(32,'linear-gradient(160deg,#00d2a8,#0077ff)',h,foot('#fff','#2b0057','#5a00c8','#fff','outfit',2,sub='192 cartões de estudo · 516 páginas',fs=44))
# 33 mapa mental
h=S(''.join(f'<path d="M540 700 L{540+1500*math.cos(a*math.pi/6)} {700+1500*math.sin(a*math.pi/6)} L{540+1500*math.cos((a+1)*math.pi/6)} {700+1500*math.sin((a+1)*math.pi/6)}Z" fill="{pal[a%6]}"/>' for a in range(12)))+box(30,24,1020,150,'#111',30,'z-index:1')+tx(50,28,980,142,72,'bricolage-grotesque','#fff','24 mapas mentais: a unidade inteira em 1 página','z-index:2;line-height:1')+pg(70,86,196,908,0)
add(33,'#fff',h,foot('#111','#fff','#ffd500','#111','bricolage-grotesque',fs=40))
# 34 jogos: 6 folhas
h=tx(30,20,1020,130,100,'nerko-one','#fff','24 jogos. Nenhum repetido.','white-space:nowrap')
J=[(14,'Labirinto da PA','#ff2e63'),(39,'Senha Secreta','#00a86b'),(64,'Quarteto das Funções','#ff9500'),(10,'Acerte o Alvo','#0a7cff'),(43,'Missão Coordenadas','#d6007a'),(65,'Arrisca ou Guarda?','#00a3a3')]
O=[(45,255),(45,282),(45,297),(45,248),(45,278),(45,257)]
for i,(p,t,c) in enumerate(J):
    x=22+(i%2)*524;y=160+(i//3 if 0 else i//2)*346;h+=box(x,y,512,336,c,24)+tx(x+16,y+8,480,56,46,'nerko-one','#fff',t,'white-space:nowrap')+win(p,x+14,y+70,484,254,560,O[i][0],O[i][1],'border-radius:14px')
add(34,'#3b0ca3',h,foot('#ffe600','#3b0ca3','#3b0ca3','#ffe600','nerko-one',sub='Com gabarito · 516 páginas · BNCC',fs=52))
# 35 estilo enem
h=tx(30,20,1020,200,92,'red-hat-display','#fff','Questões estilo Enem<br><span style="color:#ffe600">nas 24 unidades</span>','line-height:1.05')+win(18,24,236,1032,990,1150,46,160,'border-radius:26px;'+SHD)
add(35,'linear-gradient(135deg,#e6004c,#ff7b00)',h,foot('#1a1a40','#fff','#ffe600','#1a1a40','red-hat-display',sub='Resolução no gabarito · 516 páginas',fs=40))
# 36 ache o erro
h=tx(30,20,1020,196,94,'gluten','#1a0a5e','A Rafa errou uma linha.<br><span style="color:#ff005c">Qual?</span>','line-height:1.02')+win(21,24,228,1032,990,1150,43,266,'border-radius:26px;border:10px solid #ff005c;'+SHD)
add(36,'linear-gradient(160deg,#c6ff00,#00e5a0)',h,foot('#1a0a5e','#fff','#c6ff00','#1a0a5e','gluten',sub='Ache o erro em toda unidade · 516 páginas',fs=42))
# 37 prova + gabarito
h=tx(30,24,1020,190,88,'concert-one','#fff','Prova pronta.<br><span style="color:#ffe14d">Correção pronta.</span>','line-height:1.05')+pg(25,440,330,760,4,z=1)+pg(47,-30,240,760,-3,z=2)
add(37,'linear-gradient(150deg,#ff3cac,#784ba0 55%,#2b86c5)',h,foot('#ffe14d','#3d1a57','#3d1a57','#ffe14d','concert-one',sub='24 provas e gabarito com BNCC · 516 páginas',fs=44))
# 38 adaptada
h=S('<path d="M0 0 H1080 V300 Q540 420 0 300Z" fill="#ff5d8f"/>')+tx(36,26,1010,190,82,'delius' if 0 else 'mali','#fff','A turma toda no mesmo tema, com atividade adaptada','line-height:1.05')+pg(48,75,250,930,0)
add(38,'linear-gradient(180deg,#ffc2d6,#8fd3ff)',h,foot('#123a8c','#fff','#ffd84d','#123a8c','mali',sub='24 atividades adaptadas · 516 páginas · BNCC',fs=38))
# 39 clinômetro
h=S('<path d="M-60 330 A300 300 0 0 1 540 330Z" fill="#ffe14d"/>'+''.join(pth(f'M{240+255*math.cos(math.radians(a)):.0f} {330-255*math.sin(math.radians(a)):.0f} L{240+295*math.cos(math.radians(a)):.0f} {330-295*math.sin(math.radians(a)):.0f}','#111',6) for a in range(0,181,15))+pth('M240 330 L420 110','#e6004c',14))+tx(560,24,496,300,66,'paytone-one','#fff','Meça a altura da escola com canudo e barbante','line-height:1.05','r')+pg(40,90,340,900,0)
add(39,'linear-gradient(180deg,#ff6a00,#c9184a)',h,foot('#240046','#fff','#ffe14d','#240046','paytone-one',sub='24 projetos · 516 páginas · BNCC',fs=40))
# 40 editável
h=tx(30,18,1020,104,82,'plus-jakarta-sans','#fff','Mude o que quiser na folha','white-space:nowrap')+box(40,140,1000,1200,'#f3f3f7',22,SHD)+d(40,140,1000,66,'background:#c43e1c;border-radius:22px 22px 0 0')+tx(66,140,900,66,28,'poppins','#fff','Matemática 2ª série.pptx','','l')+''.join(chip(60+i*196,220,184,t,c,'#fff',25,48) for i,(t,c) in enumerate([('Textos','#5b2bff'),('Números','#e6004c'),('Gráficos','#00875f'),('Figuras','#d96a00'),('Cabeçalho','#0a63d1')]))+pg(34,110,290,860,0)+S('<rect x="208" y="373" width="648" height="68" fill="none" stroke="#5b2bff" stroke-width="6" stroke-dasharray="16 10"/>'+''.join(f'<rect x="{x-11}" y="{y-11}" width="22" height="22" fill="#fff" stroke="#5b2bff" stroke-width="5"/>' for x in(208,532,856) for y in(373,441)),5)
add(40,'linear-gradient(135deg,#ff9a00,#ff2e93)',h,foot('#240a3d','#fff','#ffb300','#240a3d','plus-jakarta-sans',sub='PowerPoint 100% editável e PDF · 516 páginas',fs=36))
if __name__=='__main__':run(A,'ME',sys.argv[1:])
