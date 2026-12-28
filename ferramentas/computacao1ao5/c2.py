from c1 import *
import c1
A={}
# 15 monstrinho
MN=[('15_1','Bolo'),('15_2','Tito'),('15_3','Quim'),('15_4','Pipa'),('15_5','Zeca'),('15_6','Lola'),('15_7','Duda'),('15_8','Beto'),('15_9','Nico')]
h=''
for i,(n,t) in enumerate(MN):
    x=30+(i%3)*345;y=440+(i//3)*212;h+=card(x,y,330,202,'#fff',20)+F(n,x+14,y+14,170,174)+tx(x+184,y,140,202,46,'londrina-solid','#4b1b87',t)
A['15']=('#ff8fc7',tx(30,16,1020,96,82,'londrina-solid','#4b1b87','Quem é o monstrinho secreto?')+''.join(card(30+i*345,124,330,140,'#4b1b87',20)+tx(40+i*345,130,310,60,40,'londrina-solid','#ffe14d',a)+tx(40+i*345,184,310,74,64,'londrina-solid','#fff',b) for i,(a,b) in enumerate([('Tem 2 olhos?','SIM'),('Tem bolinhas?','NÃO'),('Tem chifres?','SIM')]))+tx(30,274,1020,154,46,'londrina-solid','#4b1b87','O 2º ano brinca de adivinhar e aprende a separar informação com sim e não, como o computador faz',ex='line-height:1.05')+h+tx(30,1076,1020,84,46,'londrina-solid','#4b1b87','1 das 40 unidades de Computação')+ft('#4b1b87','#fff','#ffe14d','#4b1b87','londrina-solid',fs=56))
# 16 espelho pixel: borboleta
B=['0000001','0100001','0110011','0011011','0011111','0101111','1111011','0110111','0011111','0001011']
B=['00000001','01110001','11111001','11011011','11111111','01111111','00111111','01101111','01111011','00110001']
q=62;h=''
def _b(r,c):
    k=8-c
    if k==1:return '#2d1b69' if r>=1 else 0
    if k==2 and r==0:return '#2d1b69'
    up=((k-4.6)/3.5)**2+((r-2.9)/2.7)**2<=1;lo=((k-3.9)/2.7)**2+((r-7.1)/2.3)**2<=1
    if up:return '#ffd166' if ((k-4.8)/1.3)**2+((r-2.8)/1.2)**2<=1 else '#ff3d81'
    if lo:return '#06d6a0' if abs(k-4)<=.5 and abs(r-7)<=.6 else '#ff8a00'
    return 0
for r in range(10):
    for c in range(16):
        on=c<8 and _b(r,c);h+=d(44+c*q,250+r*q,q-4,q-4,f'background:{on or ("#fff" if c<8 else "#fff7d6")};border-radius:8px')
h+=d(44+8*q-6,236,8,10*q+24,'background:#d63031')
A['16']=('#2d3436',tx(30,16,1020,96,74,'unbounded','#fff','Falta metade dela')+tx(30,112,1020,110,42,'unbounded','#ffeaa7','O 2º ano pinta o outro lado, quadradinho por quadradinho',ex='line-height:1.1',wt=600)+h+tx(550+20,480,460,160,130,'unbounded','#e9c46a','?')+C(23,30,892,330,262,.07,1.0)+tx(385,892,665,120,46,'unbounded','#fff','Desenho com simetria',al='l',wt=700)+tx(385,1010,665,140,36,'poppins','#ffeaa7','Dá para fazer no papel ou no programa de desenho. A folha traz os dois jeitos.',al='l',wt=600,v='t')+ft('#ffeaa7','#2d3436','#d63031','#fff','poppins',fs=38))
# 17 números viram imagem
G=['00111100','01111110','11211211','11111111','12111121','11222211','01111110','00111100'];q=61;h=''
for r in range(8):
    for c in range(8):
        v=G[r][c];h+=d(24+c*q,300+r*q,q-2,q-2,'background:#fff')+tx(24+c*q,300+r*q,q-2,q-2,36,'space-grotesk','#111',v)+d(568+c*q,300+r*q,q-2,q-2,f'background:{dict(zip("012",["#fff","#ffc400","#6b3a12"]))[v]}')
A['17']=('#0a3df5',tx(24,18,1032,190,84,'space-grotesk','#fff','Para o computador, este sorriso é só número',ex='line-height:1.04')+tx(24,222,488,66,38,'space-grotesk','#ffc400','O que ele guarda')+tx(568,222,488,66,38,'space-grotesk','#ffc400','O que a gente vê')+h+C(30,24,816,460,330,.06,1.0)+tx(512,812,544,120,46,'space-grotesk','#fff','No 3º ano, a turma pinta e descobre',al='l',ex='line-height:1.06')+chip(512,952,170,'638',"#ffc400",'#0a3df5',48,84)+tx(696,952,360,84,38,'poppins','#fff','páginas',al='l',wt=700)+chip(512,1052,170,'50','#fff','#0a3df5',48,84)+tx(696,1052,360,84,38,'poppins','#fff','habilidades BNCC',al='l',wt=700)+ft('#ffc400','#0a3df5','#0a3df5','#fff','space-grotesk',14))
# 18 jogos
h=''
for i,(n,t) in enumerate([(8,'Trilha da Programação'),(20,'Memória Hardware e Software'),(31,'Dominó Entrada e Saída'),(37,'Batalha no Tabuleiro'),(14,'Labirinto da Segurança'),(25,'Trilha da Internet Segura')]):
    x=30+(i%3)*345;y=214+(i//3)*456;h+=C(n,x,y,330,376,.09,1.0)+tx(x,y+382,330,66,29,'chango','#fff',t,ex='line-height:1.05')
A['18']=('#e0165b',tx(30,18,1020,184,82,'chango','#fff','Parece recreio.<br>É Computação.',ex='line-height:1.04')+h+tx(30,1122,1020,44,32,'poppins','#ffe14d','6 dos jogos que já vêm prontos para imprimir',wt=700)+ft('#ffe14d','#7a0530','#7a0530','#fff','poppins',fs=38))
# 19 1º ano: tablet com 8 apps
IC1=['14_5','05_7','02_1','14_4','14_3','02_6','02_5','14_1'];h=card(24,206,560,946,'#111',50)+card(48,236,512,886,'#cdeeff',26)
for u in range(8):
    x=74+(u%2)*240;y=254+(u//2)*216;h+=card(x+40,y,140,130,['#ff7043','#ffca28','#66bb6a','#42a5f5','#ab47bc','#ec407a','#26a69a','#8d6e63'][u],34)+F(IC1[u],x+58,y+14,104,102)+tx(x,y+134,222,66,26,'baloo-2','#0d2a4a',U[0][u],ex='line-height:1')
A['19']=('#ff4f4f',tx(24,16,1032,176,72,'baloo-2','#fff','1º ano: o robô só anda se a criança der o código',ex='line-height:1.02')+h+S(10,606,206,450)+card(606,856,450,296,'#fff',26)+tx(620,866,180,130,120,'baloo-2','#ff4f4f','8')+tx(800,866,246,130,42,'baloo-2','#111','unidades em letra bastão',al='l',ex='line-height:1.02')+tx(620,1006,180,130,120,'baloo-2','#ff4f4f','7')+tx(800,1006,246,130,42,'baloo-2','#111','habilidades da BNCC',al='l',ex='line-height:1.02')+ft('#fff','#c22','#ff4f4f','#fff','baloo-2',fs=48))
# 20 2º ano: navegador com abas
h=card(24,214,1032,936,'#fff',20,'overflow:hidden')+d(24,214,1032,150,'background:#ffd9ad;border-radius:20px 20px 0 0')
for u in range(8):h+=card(34+(u%4)*255,222+(u//4)*72,247,64,'#fff' if u==2 else '#f57c00',12)+tx(40+(u%4)*255,222+(u//4)*72,235,64,26,'fredoka','#7a3a00' if u==2 else '#fff',U[1][u],ex='line-height:1')
A['20']=('#7a3a00',tx(24,16,1032,184,74,'fredoka','#fff','2º ano: 8 abas abertas e nenhuma é distração',ex='line-height:1.03')+h+S(18,44,382,484)+S(17,552,382,484)+card(100,1054,880,84,'#f57c00',42)+tx(110,1054,860,84,42,'fredoka','#fff','113 páginas do 2º ano, com gabarito e BNCC')+ft('#f57c00','#fff','#fff','#7a3a00','fredoka',fs=46))
# 21 3º ano detetive
h=''
for u in range(8):h+=card(30+(u%2)*300,776+(u//2)*92,290,84,'#fff3cf',10)+tx(36+(u%2)*300,776+(u//2)*92,278,84,29,'special-elite','#3b2a10',U[2][u],ex='line-height:1.02')
A['21']=('#2f5d46',tx(30,20,1020,150,70,'special-elite','#fff3cf','Investigação do 3º ano: verdade, dado e pegada digital',ex='line-height:1.06')+S(27,30,190,390,-2)+S(33,440,190,390,2)+card(640,690,420,460,'#fff3cf',20)+im('fg/19.png',670,700,360,440)+tx(850,190,206,190,118,'special-elite','#ffd24a','9')+tx(846,380,214,240,40,'special-elite','#fff3cf','habilidades da BNCC só neste ano',v='t',ex='line-height:1.1')+h+ft('#fff3cf','#2f5d46','#2f5d46','#fff3cf','special-elite',6,fs=40))
# 22 4º ano pixel
h=''.join(d(i*60,j,60,24,f'background:{["#ff004d","#ffa300","#ffec27","#00e436","#29adff","#83769c"][i%6]}') for i in range(18) for j in(0,1146))
for u in range(8):h+=card(30+(u%2)*515,740+(u//2)*92,505,82,'#29adff',0)+tx(40+(u%2)*515,740+(u//2)*92,485,82,42,'pixelify' if 0 else 'jersey-10','#0b1b3a',U[3][u])
A['22']=('#0b1b3a',tx(30,34,1020,150,92,'jersey-10','#ffec27','4<span style="font-size:.6em;vertical-align:.55em">o</span> ano: pixel, binário e notícia falsa',ex='line-height:.95')+S(42,30,196,370)+S(41,418,196,370)+tx(806,196,250,170,190,'jersey-10','#00e436','8')+tx(806,366,250,130,46,'jersey-10','#fff','habilidades da BNCC',ex='line-height:1')+tx(806,506,250,110,130,'jersey-10','#ff77a8','113')+tx(806,616,250,90,46,'jersey-10','#fff','páginas',v='t')+h+ft('#ffec27','#0b1b3a','#0b1b3a','#fff','poppins',0,fs=38))
# 23 5º ano
h=''
for u in range(8):h+=tx(40,700+u*55,640,55,36,'jetbrains-mono','#d8f3ff',f'<span style="color:#38f9a2">✓</span> {U[4][u]}' if 0 else f'<span style="color:#38f9a2">&gt;</span> {U[4][u]}',al='l',ex='white-space:nowrap;',wt=700)
A['23']=('linear-gradient(160deg,#0a0f2c,#2b0f5c)',tx(30,18,1020,160,70,'unbounded','#fff','5º ano: a turma cria um jogo e entende a IA',ex='line-height:1.06',wt=800)+S(49,30,188,350)+S(52,396,188,350)+card(766,188,290,492,'rgba(255,255,255,.1)',24)+tx(776,196,270,140,120,'unbounded','#38f9a2','11')+tx(776,336,270,110,34,'poppins','#fff','habilidades da BNCC',wt=700)+tx(776,450,270,130,84,'unbounded','#ffd93b','113')+tx(776,570,270,90,34,'poppins','#fff','páginas com gabarito',wt=700)+h+im('fg/21.png',700,700,360,440)+ft('#38f9a2','#0a0f2c','#0a0f2c','#fff','poppins',fs=38))
# 24 guia
T=[('5','Espalhe objetos e pergunte'),('10','A turma separa e muda o jeito'),('15','Folha: Tudo no Seu Lugar'),('15','Jogo dos monstrinhos'),('5','Feche com uma pergunta')]
h='';
for i,(m,t) in enumerate(T):
    y=300+i*132;h+=card(566,y,490,120,'#fff',18)+card(566,y,130,120,'#00796b',18)+tx(570,y+4,122,74,62,'archivo-black','#fff',m)+tx(570,y+74,122,38,26,'poppins','#fff','min',wt=600)+tx(710,y,334,120,33,'poppins','#111',t,al='l',wt=700,ex='line-height:1.12')
A['24']=('#b2ebe3',tx(24,16,1032,130,66,'archivo-black','#00483f','Nunca deu aula de Computação? Dê esta.',ex='line-height:1.03')+S(65,24,170,520)+card(566,170,490,118,'#00483f',18)+tx(576,170,470,118,44,'archivo-black','#fff','50 minutos, minuto a minuto',ex='line-height:1.04')+h+tx(24,916,250,140,150,'archivo-black','#00796b','40')+tx(280,916,270,140,38,'archivo-black','#00483f','aulas prontas como esta',al='l')+card(24,1070,1032,84,'#fff',18)+tx(40,1070,1000,84,36,'poppins','#00483f','Tema explicado + erros comuns + como avaliar',wt=700)+ft('#00483f','#fff','#fff','#00483f','archivo-black',fs=36))
# 25 40 semanas
h=''
for i in range(40):
    x=30+(i%8)*66;y=304+(i//8)*106;h+=card(x,y,60,98,'#fff',10)+tx(x,y+4,60,44,30,'poppins','#6a1b9a',str(i+1),wt=700)+f'<svg style="position:absolute;left:{x+12}px;top:{y+52}px" width=38 height=34><path d="M4 17L14 28L34 5" stroke="#00b050" stroke-width=8 fill=none stroke-linecap=round /></svg>'
A['25']=('#f3b8ff',tx(24,16,1032,150,70,'paytone-one','#4a0d6b','Chega de domingo planejando Computação',ex='line-height:1.04')+tx(24,176,540,120,46,'paytone-one','#4a0d6b','40 semanas, já com a página de cada folha',ex='line-height:1.05')+h+S(64,580,184,476,1)+tx(24,846,270,190,170,'paytone-one','#fff','200',ex='text-shadow:0 4px 0 #4a0d6b')+tx(300,846,260,190,40,'poppins','#4a0d6b','semanas planejadas: 40 para cada um dos 5 anos',al='l',wt=700,ex='line-height:1.12')+card(24,1050,1032,100,'#4a0d6b',20)+tx(40,1050,1000,100,42,'paytone-one','#fff','Planejamento do 1º, 2º, 3º, 4º e 5º ano')+ft('#4a0d6b','#fff','#ffe14d','#4a0d6b','paytone-one',fs=43))
# 26 busca
R=[('Computador de Papel','A turma programa com 72 cartões e 20 desafios',13),('Toda missão tem versão sem computador','Está escrito na própria folha do aluno',42),('40 aulas explicadas passo a passo','Para quem nunca ensinou Computação',65),('As 50 habilidades da BNCC Computação','Com o quadro de páginas no guia',63)]
h=''
for i,(a,b,n) in enumerate(R):
    n={13:59}.get(n,n);y=352+i*200;h+=C(n,40,y,190,186,.1,1.35,-30,'border-radius:14px;border:3px solid #cfd6e4;')+tx(254,y+4,786,94,44,'poppins','#1a3fd1',a,al='l',wt=700,ex='line-height:1.05')+tx(254,y+98,786,84,33,'poppins','#444',b,al='l',wt=500,v='t')
A['26']=('#fff',tx(40,20,1000,110,64,'poppins','#111','O que toda professora procura'[:0]+'Você já procurou isto?',al='l')+card(40,140,1000,104,'#fff',52,'border:5px solid #1a3fd1;box-shadow:0 8px 20px rgba(0,0,0,.14)')+im('fg/14_8.png',66,162,60,60)+tx(142,140,880,104,42,'poppins','#111','aula de computação sem computador',al='l',wt=600,ex='white-space:nowrap;')+tx(40,262,1000,72,40,'poppins','#0a8f4d','Achou: 638 páginas prontas',al='l')+h+ft('#1a3fd1','#fff','#fff','#1a3fd1','poppins',fs=38))
# 27 conversa com o robô
def bal(x,y,w,h_,t,me,s=40):return card(x,y,w,h_,'#5b3df5' if me else '#fff',34,f'border-bottom-{"right" if me else "left"}-radius:6px;')+tx(x+26,y+8,w-52,h_-16,s,'poppins','#fff' if me else '#1b1440',t,al='l',wt=600,ex='line-height:1.16')
A['27']=('#dcd6ff',d(0,0,1080,130,'background:#1b1440')+card(28,15,100,100,'#fff',50)+F('02_1',46,24,64,82)+tx(150,10,900,64,44,'poppins','#fff','Robô da apostila',al='l')+tx(150,70,900,44,28,'poppins','#b9a9ff','personagem do material',al='l',wt=500)+bal(300,154,752,104,'Nunca dei aula de Computação.',1)+bal(28,276,800,150,'Tudo bem! São <b style="font-weight:800">40 aulas</b> com a fala e o tempo de cada parte.',0)+bal(300,444,752,104,'Minha escola nem tem computador.',1)+bal(28,566,800,150,'Toda missão tem versão no papel. E eu ando com <b style="font-weight:800">72 cartões</b>!',0)+bal(300,734,752,104,'E a BNCC?',1)+card(28,856,1024,300,'#fff',34)+C(63,48,872,330,268,.3,1.0,0,'border-radius:16px;border:3px solid #dcd6ff;')+tx(404,866,240,150,140,'poppins','#5b3df5','50',al='l')+tx(620,866,420,150,42,'poppins','#1b1440','habilidades, todas no quadro do guia',al='l',wt=700,ex='line-height:1.1')+tx(404,1016,630,130,38,'poppins','#1b1440','1º ano 7 · 2º ano 6 · 3º ano 9<br>4º ano 8 · 5º ano 11 · geral 9',al='l',wt=600)+ft('#1b1440','#fff','#5b3df5','#fff','poppins',fs=38))
if __name__=='__main__':run({k:(b,h,'') for k,(b,h) in A.items()},'CP',sys.argv[1:])
