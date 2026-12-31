from base import *
import sys
# 01 tabela 1ª série
h=tx(40,26,1000,92,78,'gabarito','#fff','A 1ª série inteira, <span style="color:#c8ff2e">resolvida</span>','white-space:nowrap')
for i,(a,b) in enumerate(T[1]):
    y=136+i*67;h+=box(32,y,1016,61,['#fff','#efe6ff'][i%2],14)+d(32,y,64,61,'background:#c8ff2e;border-radius:14px 0 0 14px')+tx(32,y,64,61,38,'gabarito','#3a0fa0',i+1)+tx(114,y,350,61,33,'gabarito','#2a0a78',a,'white-space:nowrap','l')+tx(470,y,564,61,26,'poppins','#3d2a70',b,'white-space:nowrap','l',wt=600)
h+=pg(12,-14,712,440,-4)+pg(14,648,712,440,4)+pg(8,300,690,480,0,z=2)
add(1,'linear-gradient(160deg,#6a24f0,#3a0fa0)',h,foot('#c8ff2e','#2a0a78','#2a0a78','#c8ff2e'))
# 02 sumário 2ª série + folha enorme
h=tx(36,30,560,190,92,'changa-one','#fff','2ª série:<br>o ano todo','',"l")
for i,(a,b) in enumerate(T[2]):
    y=236+i*117;h+=box(28,y,500,107,'#fff',20)+tx(38,y+6,72,95,64,'changa-one',['#ff4f2e','#00a88f'][i%2],i+1)+tx(112,y+10,408,46,34,'changa-one','#222',a,'white-space:nowrap','l')+tx(112,y+54,408,46,22,'poppins','#555',b,'line-height:1.12','l',wt=600)
h+=pg(32,572,40,800,2,z=0)+d(0,0,0,0)
h=h.replace('z-index:0;border-radius:4px','z-index:0;border-radius:4px')
add(2,'linear-gradient(150deg,#ff7a45,#ff3d2e)',h,foot('#0b3b36','#fff','#ffd84d','#222','changa-one',2))
# 03 painel 3ª série
h=S(''.join(f'<rect x="{x}" y="0" width="90" height="1350" fill="#ffc400"/>' for x in range(0,1080,180)))+tx(40,28,1000,110,100,'squada-one','#111','MATEMÁTICA · 3ª SÉRIE','white-space:nowrap')
C3=['#ff2e63','#0a7cff','#00a86b','#8a2be2','#ff7a00','#0fb5ba','#d6007a','#3f51ff']
for i,(a,b) in enumerate(T[3]):
    y=150+(i//2)*132;x=30+(i%2)*515;h+=box(x,y,505,122,C3[i],18)+tx(x+12,y+8,84,106,84,'squada-one','#fff',i+1)+tx(x+104,y+12,392,54,42,'squada-one','#fff',a,'white-space:nowrap','l')+tx(x+104,y+62,392,52,23,'poppins','#fff',b,'line-height:1.1','l',wt=600)
h+=pg(61,20,700,520,-2)+pg(60,540,700,520,2)
add(3,'#ffd500',h,foot('#111','#fff','#ffd500','#111','squada-one',fs=54))
# 04 escada 3 colunas
h=tx(40,26,1000,150,74,'sora','#fff','Toda a Matemática do<br>Ensino Médio em 3 cadernos')
for s,(c,fg,y,p) in {1:('#b8f34a','#1c3d00',300,8),2:('#38e8d6','#00403a',250,34),3:('#ffcf33','#4a3200',200,59)}.items():
    x=20+(s-1)*350;h+=box(x,y,340,1100,c,30)+tx(x+20,y+16,300,62,54,'sora',fg,f'{s}ª série','','l')+tx(x+20,y+78,300,36,26,'poppins',fg,'172 páginas','','l',wt=700)
    for i,(a,b) in enumerate(T[s]):h+=tx(x+20,y+122+i*45,312,43,25,'poppins',fg,'• '+a,'white-space:nowrap','l',wt=700)
    h+=pg(p,x+10,y+496,320,0,z=2)
add(4,'linear-gradient(170deg,#ff2f92,#7b1fe0)',h,foot('#1b0b3b','#fff','#ffcf33','#1b0b3b','sora',fs=38))
# 05 tabela periódica
SY=[['Nm','Rz','Fu','Af','Qd','Ex','Lg','Pq'],['Tr','Sn','Sl','Ar','Mv','Es','Cb','Pb'],['Fi','Et','Dc','Ga','Dp','Al','Rf','Gm']]
NMZ=[['Números','Razão','Função','Afim e PA','Quadrática','Exponencial','Logaritmo','Gráficos'],['Triângulos','Seno','Sistemas','Áreas','Movimentos','Espacial','Combinatória','Probabil.'],['Financeira','Estatística','Decisões','Analítica','Dados','Algoritmos','Funções','Medidas']]
CC=[['#b8f34a','#96e02b'],['#38e8d6','#19cbb9'],['#ffcf33','#ffb300']]
h=tx(30,24,1020,130,66,'unbounded','#fff','A tabela periódica da<br>Matemática','line-height:1.04')
for s in range(3):
    h+=tx(24,158+s*246,1032,34,26,'poppins',CC[s][0],f'{s+1}ª SÉRIE · 172 PÁGINAS','letter-spacing:3px','l')
    for i in range(8):
        x=22+(i%4)*261;y=194+s*246+(i//4)*102;h+=box(x,y,253,96,CC[s][(i+i//4)%2],14)+tx(x+190,y+4,54,32,24,'poppins','#111',s*8+i+1,'','r')+tx(x+14,y+2,170,58,48,'unbounded','#111',SY[s][i],'white-space:nowrap','l')+tx(x+14,y+58,232,34,26,'poppins','#111',NMZ[s][i],'white-space:nowrap','l')
h+=win(61,22,912,338,300,900,44,215,'border-radius:18px 18px 0 0')+win(34,371,912,338,300,760,44,212,'border-radius:18px 18px 0 0')+win(46,720,912,338,300,590,140,216,'border-radius:18px 18px 0 0')
add(5,'#14102e',h,foot('#fff','#14102e','#ff2f92','#fff','unbounded',fs=32))
# 06 capas gigantes
h=S(''.join(f'<circle cx="540" cy="760" r="{r}" fill="{c}"/>' for r,c in[(900,'#ff5fa2'),(740,'#ff86bb'),(580,'#ffb0d2'),(420,'#ffd9ea')]))+tx(40,26,1000,170,132,'carter-one','#fff','516 PÁGINAS','white-space:nowrap;text-shadow:0 6px 0 #a3004f')+tx(40,196,1000,60,44,'poppins','#fff','O Ensino Médio inteiro de Matemática')
h+=pg(3,-40,330,560,-9)+pg(50,560,330,560,9)+pg(26,220,280,640,0,z=3)
for x,t,c in[(40,'1ª série','#b8f34a'),(420,'2ª série','#38e8d6'),(800,'3ª série','#ffcf33')]:h+=chip(x,1104,240,t,c,'#111',42,74,'carter-one')
add(6,'#ff2f86',h,foot('#4a0026','#fff','#ffcf33','#4a0026','carter-one',fs=42))
# 07 metrô
L=[('#2ecc40','1ª SÉRIE',T[1]),('#00a8e8','2ª SÉRIE',T[2]),('#ff9500','3ª SÉRIE',T[3])];g='';h=''
for s,(c,t,l) in enumerate(L):
    x=52+s*350;g+=pth(f'M{x} 210 V880',c,20);h+=chip(x-28,170,290,'LINHA '+t,c,'#fff',30,60,'anybody')
    for i,(a,b) in enumerate(l):g+=f'<circle cx="{x}" cy="{268+i*82}" r="17" fill="#fff" stroke="#111" stroke-width="7"/>';h+=tx(x+34,268+i*82-36,270,72,31,'anybody','#111',a,'line-height:1','l')
h+=S(g)+tx(30,22,1020,130,78,'anybody','#111','24 estações até o fim<br>do Ensino Médio','line-height:1')
h+=win(6,20,920,340,300,1020,68,224,'border:8px solid #2ecc40;border-radius:20px')+win(28,370,920,340,300,860,40,216,'border:8px solid #00a8e8;border-radius:20px')+win(55,720,920,340,300,860,40,285,'border:8px solid #ff9500;border-radius:20px')
add(7,'#f4f6ff',h,foot('#111','#fff','#ff9500','#111','anybody',fs=40))
# 08 bento de números
h=tx(36,24,1010,74,62,'rethink-sans','#1a1240','O que chega para a sua aula','white-space:nowrap')
def bt(x,y,w,hh,c,fg,n,t,p=None):
    o=box(x,y,w,hh,c,30)+tx(x+24,y+12,w-48,120,112,'rethink-sans',fg,n,'letter-spacing:-4px','l')+tx(x+26,y+124,w-50,44,31,'poppins',fg,t,'white-space:nowrap','l')
    if p:o+=win(p[0],x+20,y+182,w-40,hh-182,p[1],p[2],p[3],'border-radius:18px 18px 0 0')
    return o
h+=bt(28,110,640,520,'#5b2bff','#fff','516','páginas em 3 cadernos',(8,720,40,150))+bt(684,110,368,520,'#ff4d6d','#fff','192','cartões de estudo',(51,620,40,240))+bt(28,646,368,540,'#00c2a8','#00332c','24','jogos e desafios',(41,620,40,185))+bt(412,646,640,250,'#ffc928','#3d2b00','24','mapas mentais')+tx(438,814,240,72,31,'poppins','#3d2b00','e 24 provas','','l',v='t')+box(412,912,312,274,'#ff7a1a',30)+tx(432,922,272,130,112,'rethink-sans','#fff','40','','l')+tx(434,1040,280,120,31,'poppins','#fff','semanas<br>planejadas<br>por série','','l')+box(740,912,312,274,'#1a1240',30)+tx(760,922,272,130,112,'rethink-sans','#c8ff2e','43','','l')+tx(762,1040,280,120,31,'poppins','#fff','habilidades<br>da BNCC no<br>conjunto','','l')
h+=win(70,770,662,266,218,430,60,250,'border-radius:18px')
add(8,'#ece8ff',h,foot('#fff','#1a1240','#5b2bff','#fff','rethink-sans',2,fs=42))
# 09 40 semanas
h=tx(20,-20,520,330,330,'big' if 0 else 'saira-extra-condensed','#fff','40','letter-spacing:-8px')+tx(500,40,550,210,66,'saira-extra-condensed','#043b2c','SEMANAS DE<br>MATEMÁTICA JÁ<br>PLANEJADAS','','l')+pg(5,90,280,900,0)
add(9,'linear-gradient(180deg,#12d18e,#00b8d9)',h,foot('#043b2c','#fff','#ffe14d','#043b2c','saira-extra-condensed',1,fs=52))
# 10 jornal
h=d(24,20,1032,1190,'background:#fffaf0;box-shadow:0 20px 50px rgba(0,0,0,.35)')+tx(50,34,980,110,96,'gloock','#111','Diário da Matemática','white-space:nowrap')+d(50,146,980,5,'background:#111')+tx(50,154,980,36,24,'poppins','#111','3ª SÉRIE · UNIDADE 1: MATEMÁTICA FINANCEIRA','letter-spacing:3px',wt=700)+d(50,194,980,3,'background:#111')
h+=tx(50,208,980,220,98,'gloock','#d3122a','Dívida de R$ 1.000<br>passa de R$ 6.000','line-height:1.02')+tx(50,430,980,50,34,'poppins','#222','Em 24 meses, a 8% ao mês. Sua turma calcula nesta folha:',wt=600)+pg(60,130,500,820,0,'box-shadow:0 6px 20px rgba(0,0,0,.25);border:2px solid #111')
add(10,'#e3b505',h,foot('#d3122a','#fff','#fff','#d3122a','gloock',fs=40))
# 11 pH
ph=['#e02020','#f0561d','#f98c1b','#fbbf1e','#f7e12a','#c9ee4a','#8fe03a','#4fd45c','#2fd08f','#22cdb9','#2bb4ee','#4b90f5','#6f7bf2','#9a7cf5','#8a4fe8']
h=S(''.join(f'<rect x="{i*72}" y="0" width="73" height="1350" fill="{c}"/>' for i,c in enumerate(ph)))+box(34,30,1012,236,'#fff',34,'z-index:1')+tx(60,38,960,220,82,'dynapuff','#111','O limão é <span style="color:#e02020">1.000 vezes</span><br>mais ácido que o café','z-index:2;line-height:1.08')+pg(17,95,290,890,-1)
add(11,'#fff',h,foot('#111','#fff','#f7e12a','#111','dynapuff',sub='Logaritmos · 516 páginas · PDF e PowerPoint'))
# 12 terremotos
random.seed(3);x=0;p='M0 350';
while x<1080:
    a=random.choice([8,14,10,18])*(1+9*math.exp(-((x-620)/150)**2));p+=f' L{x+9} {350-a*.75:.0f} L{x+18} {350+a*.75:.0f}';x+=18
h=S(pth(p,'#ffe14d',7))+tx(36,24,1010,200,96,'black-ops-one','#fff','1 PONTO A MAIS.<br><span style="color:#ffe14d">32× MAIS ENERGIA.</span>','line-height:1.05','l')+pg(16,110,440,880,1.2,z=2)
add(12,'linear-gradient(180deg,#e8262a,#8f0f3f)',h,foot('#2b0514','#fff','#ffe14d','#2b0514','black-ops-one',sub='Logaritmos na prática · 516 páginas · BNCC',fs=36))
# 13 grãos
h=S(''.join(f'<rect x="{i*135}" y="{j*135}" width="135" height="135" fill="#ff9f1c"/>' for i in range(8) for j in range(10) if (i+j)%2))+''.join(tx(i*135,8,135,119,[76,76,76,76,66,66,66,54][i],'rammetto-one','#5a1a00',str(2**i)) for i in range(8))+box(30,146,1020,168,'#5a1a00',26)+tx(50,150,980,160,62,'rammetto-one','#ffe9a8','Quantos grãos cabem<br>na casa 64?','line-height:1.1')+pg(13,80,336,920,0)
add(13,'#ffd166',h,foot('#5a1a00','#fff','#ffd166','#5a1a00','rammetto-one',1,sub='Exponencial e PG · 516 páginas · BNCC',fs=34))
# 14 roda-gigante
w='';cx,cy,R=262,318,215
for k in range(12):
    a=k*math.pi/6;X,Y=cx+R*math.cos(a),cy+R*math.sin(a);w+=pth(f'M{cx} {cy} L{X} {Y}','#fff',5)+f'<circle cx="{X}" cy="{Y}" r="26" fill="{["#ffe14d","#ff4fa3","#39e6c8"][k%3]}" stroke="#fff" stroke-width="5"/>'
h=S(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#fff" stroke-width="10"/>'+w+pth(f'M{cx} {cy} L120 700 M{cx} {cy} L380 700','#fff',12)+pth('M0 1130 '+' '.join(f'L{x} {1130-60*math.sin(x/110):.0f}' for x in range(0,1100,10)),'#ffe14d',12))+tx(500,34,560,250,80,'grandstander','#fff','O seno começa numa volta de roda-gigante','line-height:1.03','l')+pg(28,330,300,800,3,z=2)
add(14,'linear-gradient(180deg,#0077ff,#7a2bff)',h,foot('#160a4a','#fff','#ffe14d','#160a4a','grandstander',sub='Funções trigonométricas · 516 páginas · BNCC'))
# 15 ilha do tesouro
h=tx(40,20,1000,220,96,'fugaz-one','#fff','Só abre o baú quem<br>usar <span style="color:#ffe14d">Pitágoras</span>','line-height:1.06;text-shadow:0 5px 0 rgba(0,60,80,.5)')+pg(32,60,262,960,-1.5)
add(15,'linear-gradient(180deg,#00b4d8,#0096c7 40%,#f4c95d 40.2%)',h,foot('#7a3e00','#fff','#ffe14d','#7a3e00','fugaz-one',sub='24 jogos e desafios · 516 páginas · BNCC',fs=40))
# 16 corrida dos cavalos
h=S(''.join(f'<rect x="0" y="{j*96}" width="1080" height="48" fill="#17a34a"/>' for j in range(14))+''.join(f'<rect x="{1010+(i%2)*35}" y="{i*35}" width="35" height="35" fill="{"#fff" if (i//1)%2 else "#111"}"/>' for i in range(36)))+box(30,26,950,216,'#ffe14d',26)+tx(50,32,910,204,88,'racing-sans-one','#111','Cavalo 7 ou cavalo 2:<br>qual chega primeiro?','line-height:1.08')+pg(33,60,270,900,0)
add(16,'#15803d',h,foot('#111','#fff','#ffe14d','#111','racing-sans-one',sub='Probabilidade · 516 páginas · PDF e PowerPoint',fs=44))
# 17 python
h=box(24,24,1032,330,'#0d1117',24)+''.join(f'<div style="position:absolute;left:{52+i*38}px;top:46px;width:24px;height:24px;border-radius:50%;background:{c}"></div>' for i,c in enumerate(['#ff5f56','#ffbd2e','#27c93f']))+tx(50,84,980,250,50,'jetbrains-mono','#7ee787','<span style="color:#ff7b72">for</span> aula <span style="color:#ff7b72">in</span> matematica:<br>&nbsp;&nbsp;turma.<span style="color:#d2a8ff">programa</span>()<br><span style="color:#8b949e"># com ou sem computador</span>','line-height:1.35','l')+pg(67,40,384,1000,0)
add(17,'linear-gradient(135deg,#00d2ff,#3a7bd5 50%,#a100ff)',h,foot('#0d1117','#fff','#7ee787','#0d1117','jetbrains-mono',sub='Algoritmos e Python · 516 páginas · BNCC',fs=33))
# 18 planta baixa
h=S(''.join(pth(f'M{x} 0 V1350','#5aa9ff',1.5) for x in range(0,1080,45))+''.join(pth(f'M0 {y} H1080','#5aa9ff',1.5) for y in range(0,1350,45)))+tx(36,26,1010,190,84,'chakra-petch','#fff','ÁREA SE APRENDE<br>DESENHANDO A CASA','line-height:1.06')+pg(62,80,232,920,1.5)
add(18,'#0b57d0',h,foot('#ff8a00','#fff','#0b2a66','#fff','chakra-petch',sub='Geometria e medidas · 516 páginas · BNCC',fs=42))
# 19 detetive dos gráficos (zoom)
h=tx(36,26,1010,100,74,'staatliches','#ffe14d','"SUBO E DESÇO NO BALANÇO"','white-space:nowrap')+tx(36,118,1010,110,96,'staatliches','#fff','QUAL GRÁFICO É ESSE?','white-space:nowrap')+win(12,30,244,1020,956,1120,48,154,'border-radius:26px;'+SHD)
add(19,'linear-gradient(160deg,#d0006f,#ff4d00)',h,foot('#fff','#7a0040','#d0006f','#fff','staatliches',sub='O que é função · 516 páginas · BNCC',fs=50))
# 20 enigma
h=tx(36,20,1010,120,108,'coiny','#fff','27 ou 36?')+tx(36,136,1010,56,42,'poppins','#fff','Só acerta quem respeita a ordem das operações')+win(41,30,210,1020,990,1115,43,168,'border-radius:30px;border:12px solid #ffe14d;'+SHD)
add(20,'linear-gradient(135deg,#ff2d95,#ff8a00)',h,foot('#4b0082','#fff','#ffe14d','#4b0082','coiny',sub='24 jogos e desafios · 516 páginas · BNCC',fs=36))
if __name__=='__main__':run(A,'ME',sys.argv[1:])
