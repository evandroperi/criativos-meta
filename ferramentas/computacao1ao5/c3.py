from c2 import *
A={}
# 28 explorador de arquivos
R=[('Livro do 1º ano','56',CO[0]),('Livro do 2º ano','56',CO[1]),('Livro do 3º ano','56',CO[2]),('Livro do 4º ano','56',CO[3]),('Livro do 5º ano','56',CO[4]),('Guia do Professor','54','#00897b'),('Computador de Papel','13','#ff5a36'),('Gabaritos com BNCC','291','#455a64')]
def fold(x,y,c,s=1):return f'<svg style="position:absolute;left:{x}px;top:{y}px" width={92*s} height={72*s} viewBox="0 0 92 72"><path d="M4 12a8 8 0 0 1 8-8h22l10 11h36a8 8 0 0 1 8 8v37a8 8 0 0 1-8 8H12a8 8 0 0 1-8-8z" fill="{c}"/><path d="M4 26h84v34a8 8 0 0 1-8 8H12a8 8 0 0 1-8-8z" fill="#fff" opacity=".28"/></svg>'
h=win(30,176,1020,800,'Computação 1º ao 5º Ano','#20304f','#fff','#fff','poppins',22)
for i,(a,b,c) in enumerate(R):
    y=250+i*89;h+=(d(30,y,1020,89,'background:#f0f4fb') if i%2==0 else '')+fold(62,y+9,c)+tx(176,y,560,89,42,'poppins','#16233f',a,al='l',wt=700)+tx(720,y,140,89,60,'archivo-black',c,b,al='r')+tx(872,y,170,89,32,'poppins','#16233f','páginas',al='l',wt=600)
A['28']=('#ffb703',tx(30,18,1020,146,68,'archivo-black','#16233f','Abra a pasta. O ano inteiro está aqui dentro.',ex='line-height:1.04')+h+card(30,996,1020,154,'#16233f',22)+tx(60,996,560,154,150,'archivo-black','#ffb703','638',al='l')+tx(410,996,620,154,44,'poppins','#fff','páginas em PDF para imprimir e PowerPoint para editar',al='l',wt=700,ex='line-height:1.12')+ft('#16233f','#fff','#ffb703','#16233f','archivo-black',fs=36))
# 29 soma
h=''
for i,(n,t,c) in enumerate([('280','folhas nos 5 livros do aluno','#ff6b9d'),('54','páginas de guia, com 40 aulas prontas','#ffd166'),('13','folhas do Computador de Papel','#7ae582'),('291','páginas de gabarito com BNCC','#5ad1ff')]):
    y=24+i*200;h+=tx(24,y,90,186,120,'bowlby-one','#fff','+' if i else '')+tx(110,y,430,186,190,'bowlby-one',c,n,al='r')+tx(570,y,490,186,44,'poppins','#fff',t,al='l',wt=700,ex='line-height:1.12')
A['29']=('#3a0ca3',h+d(40,836,1000,14,'background:#fff;border-radius:7px')+tx(24,856,640,296,290,'bowlby-one','#fff','638')+tx(680,856,380,296,56,'poppins','#ffd166','páginas de Computação, do 1º ao 5º ano',al='l',ex='line-height:1.08')+ft('#ffd166','#3a0ca3','#3a0ca3','#fff','poppins',fs=38))
# 30 internet segura
A['30']=('#0f172a',tx(24,16,1032,150,72,'paytone-one','#fff','O aluno do 2º ano clicaria aqui?',ex='line-height:1.04')+card(40,190,480,950,'#000',64,'border:8px solid #475569')+card(66,216,428,898,'#e2e8f0',44)+card(190,230,180,34,'#000',17)+tx(80,290,400,60,38,'poppins','#0f172a','Mensagem nova')+card(88,366,384,330,'#fff',30)+tx(108,376,344,110,42,'poppins','#0f172a','Seu jogo vai acabar!',al='l',ex='line-height:1.08')+tx(108,486,344,200,38,'poppins','#334155','Mande a senha para ganhar mais vidas.',al='l',wt=600,v='t',ex='line-height:1.18')+card(88,730,384,110,'#16a34a',26)+tx(100,730,360,110,52,'paytone-one','#fff','OK')+card(88,860,384,110,'#dc2626',26)+tx(100,860,360,110,52,'paytone-one','#fff','PERIGO')+F('05_6',230,985,100,116)+C(24,550,190,500,420,.13,1.05,-12)+tx(550,628,500,60,38,'paytone-one','#facc15','A folha: Clicar ou Não Clicar?')+''.join(card(550,700+i*74,500,66,'#1e293b',14)+tx(566,700+i*74,468,66,33,'poppins','#fff',t,al='l',wt=700) for i,t in enumerate(['Senhas e cuidados','Dados pessoais','Direito de imagem','Notícia falsa','Tempo de tela','Respeito na internet']))+ft('#facc15','#0f172a','#0f172a','#fff','paytone-one',fs=43))
# 31 IA
I=[('1º','É gente ou é máquina?',12),('2º','Máquinas que respondem',22),('3º','A máquina também aprende',34),('4º','Foto real ou feita por IA?',44),('5º','8 unidades, uma só de IA',52)]
I[4]=('5º','Uma unidade inteira de IA',52)
h=''
for i,(a,t,n) in enumerate(I):
    y=212+i*154;h+=card(24,y,1032,144,'#fff',24)+card(24,y,150,144,['#ff4d6d','#ff9f1c','#2ec4b6','#3a86ff','#8338ec'][i],24)+tx(30,y,138,144,84,'righteous','#fff',a)+tx(196,y,560,144,47,'righteous','#17104a',t,al='l',ex='line-height:1.06')+C(n,784,y+8,256,128,{12:.22,22:.27,34:.21,44:.27,52:.2}[n],1.0,0,'border-radius:12px;')
A['31']=('linear-gradient(150deg,#17104a,#4b1fb8 60%,#c026d3)',tx(24,16,1032,186,74,'righteous','#fff','Inteligência artificial do 1º ao 5º ano, sem abrir nenhuma IA',ex='line-height:1.04')+h+tx(24,990,860,166,42,'poppins','#fff','O que é, como aprende e por que erra. A demonstração fica só com o professor.',al='l',wt=700,ex='line-height:1.14')+F('03_9',900,988,156,170)+ft('#fff','#17104a','#c026d3','#fff','righteous',fs=44))
# 32 batalha
g=88;h='';X0=110;Y0=270
for c in range(7):h+=tx(X0+c*g,Y0-60,g,56,44,'rammetto' if 0 else 'alfa-slab-one','#fff','ABCDEFG'[c])
for r in range(7):
    h+=tx(X0-76,Y0+r*g,70,g,44,'alfa-slab-one','#fff',str(r+1))
    for c in range(7):h+=d(X0+c*g+2,Y0+r*g+2,g-4,g-4,'background:#bfe9ff;border-radius:8px')
def boat(c,r,n,co):return d(X0+c*g+10,Y0+r*g+14,g-20,n*g-28,f'background:{co};border-radius:40px 40px 14px 14px;box-shadow:0 5px 0 rgba(0,0,0,.3)')
h+=boat(2,2,2,'#e63946')+d(X0+4*g+14,Y0+1*g+10,3*g-28,g-20,'background:#334155;border-radius:14px 40px 40px 14px;box-shadow:0 5px 0 rgba(0,0,0,.3)')+boat(0,5,1,'#f4a300')+boat(5,4,1,'#f4a300')
h+=d(X0+2*g+20,Y0+3*g+20,g-40,g-40,'background:#fff;border-radius:50%')+tx(X0+2*g,Y0+3*g,g,g,40,'alfa-slab-one','#e63946','?')
A['32']=('#0077b6',tx(24,14,1032,176,78,'alfa-slab-one','#fff','“C4!” Foi água ou acertou o barco?',ex='line-height:1.04')+h+C(37,752,212,304,430,.1,1.0)+tx(752,656,304,170,38,'poppins','#fff','Batalha no Tabuleiro, 4º ano',wt=700,ex='line-height:1.12')+card(24,912,1032,236,'#fff',26)+tx(48,922,984,96,46,'alfa-slab-one','#0077b6','Brincando, ele aprende matriz e coordenadas')+''.join(tx(48+i*330,1018,130,120,74,'alfa-slab-one','#e63946',n)+tx(182+i*330,1018,190,120,34,'poppins','#111',t,al='l',wt=700) for i,(n,t) in enumerate([('50','códigos BNCC'),('40','aulas prontas'),('20','desafios')]))+ft('#023e63','#fff','#ffd166','#023e63','alfa-slab-one',fs=36))
# 33 blocos
BL=[('quando a aula de Computação começar','#ffbf00','#3a2a00',0),('abra o Guia do Professor','#4c97ff','#fff',0),('repita 40 vezes','#ff8c1a','#fff',0),('dê uma aula pronta','#9966ff','#fff',1),('se não tiver computador, então','#ff8c1a','#fff',1),('use a versão no papel','#0fbd8c','#fff',2),('confira o gabarito com BNCC','#cf63cf','#fff',1),('entregue a Carteira de Programador','#4c97ff','#fff',0)]
h='';y=196
for t,c,f,l in BL:
    w=960-l*70;h+=d(50+l*70,y,w,102,f'background:{c};border-radius:14px;box-shadow:inset 0 -8px 0 rgba(0,0,0,.18)')+d(50+l*70+44,y+100,70,14,f'background:{c};border-radius:0 0 10px 10px;z-index:2')+tx(50+l*70+30,y,w-60,98,43,'poppins',f,t,al='l',wt=700);y+=112
h+=d(50,196+3*112-10,34,4*112+12,'background:#ff8c1a')+d(120,196+5*112-10,34,112+12,'background:#ff8c1a')
A['33']=('#f3f6ff',tx(30,18,1020,164,72,'fredoka','#26315c','Monte a sua aula de Computação em 8 blocos',ex='line-height:1.04')+h+tx(30,1096,1020,66,38,'fredoka','#26315c','Da seta no papel ao jogo no computador: 638 páginas')+ft('#26315c','#fff','#ffbf00','#3a2a00','fredoka',fs=46))
# 34 fases de jogo
h=''
for i,t in enumerate(['Robô, setas e senhas','Repetição e robô coletor','Dados e pesquisa segura','Pixel art e código 0 e 1','Jogo no Scratch e IA']):
    y=270+i*166;h+=d(30,y,1020,152,f'background:#12122e;border:8px solid {CO[i]}')+tx(50,y,300,152,34,'press-start-2p',['#ff6b6b','#ffa94d','#69db7c','#74c0fc','#d0a2ff'][i],f'FASE {i+1}<br><span style="font-size:.72em;color:#fff">{i+1}º ANO</span>',al='l',ex='line-height:1.6')+tx(330,y,560,152,48,'vt323','#fff',t,al='l',ex='line-height:.95')+F(['11_1','11_2','11_6','11_7','02_1'][i],910,y+14,120,122)
A['34']=('#05051a',tx(24,22,1032,120,44,'press-start-2p','#ffe600','5 FASES, 1 TURMA PROGRAMADORA',ex='line-height:1.4')+tx(30,160,340,90,34,'press-start-2p','#00f0a8','PÁG 638',al='l')+tx(370,160,340,90,34,'press-start-2p','#ff5ec4','BNCC 50')+tx(710,160,340,90,34,'press-start-2p','#4cc9ff','AULAS 40',al='r')+h+tx(30,1098,1020,64,46,'vt323','#ffe600','40 unidades, 8 em cada fase')+ft('#ffe600','#05051a','#05051a','#fff','poppins',0,fs=38))
# 35 carteira
A['35']=('#0fa968',tx(24,16,1032,156,74,'patua-one','#fff','Terminou os desafios? Ganha carteira de programador.',ex='line-height:1.05')+card(60,196,960,540,'#fff',36,'box-shadow:0 20px 40px rgba(0,0,0,.35);transform:rotate(-2deg)')+f'<div style="position:absolute;left:0;top:0;width:1080px;height:1170px;transform:rotate(-2deg)">'+card(60,196,960,110,'#1e50d8','36px 36px 0 0'[:2],'')+tx(80,196,920,110,58,'patua-one','#fff','PROGRAMADOR(A) DE PAPEL')+card(100,336,270,330,'#e3ecff',24)+F('02_1',130,350,210,300)+tx(410,336,580,70,44,'poppins','#111','Nome: ______________',al='l',wt=600)+''.join(card(410+(i%2)*290,430+(i//2)*104,276,90,'#eef3ff',16)+card(426+(i%2)*290,448+(i//2)*104,54,54,'#0fa968',12)+f'<svg style="position:absolute;left:{435+(i%2)*290}px;top:{460+(i//2)*104}px" width=38 height=32><path d="M4 16L14 27L34 4" stroke="#fff" stroke-width=7 fill=none /></svg>'+tx(492+(i%2)*290,430+(i//2)*104,184,90,42,'poppins','#111',t,al='l',wt=700) for i,t in enumerate(['Fácil','Médio','Difícil','Mestre']))+tx(410,644,580,66,40,'poppins','#111','Assinatura: __________',al='l',wt=600)+'</div>'+C(60,30,790,480,360,.02,1.0)+tx(540,776,510,130,130,'patua-one','#ffe14d','20')+tx(540,900,510,64,46,'patua-one','#fff','desafios em 4 níveis')+tx(540,968,510,110,100,'patua-one','#ffe14d','72')+tx(540,1072,510,80,46,'patua-one','#fff','cartões para programar')+ft('#063d27','#fff','#ffe14d','#063d27','patua-one',fs=48))
# 36 gabarito
A['36']=('#fff0f0',tx(24,16,1032,150,70,'archivo-black','#a30d14','A resposta e o código da BNCC, juntos na folha',ex='line-height:1.04')+S(66,24,196,516,-1.2)+card(560,196,496,190,'#fff',24,'border:8px solid #e01020;box-shadow:0 12px 26px rgba(0,0,0,.2)')+tx(580,206,456,60,38,'poppins','#a30d14','Habilidades desta folha',wt=700)+tx(580,266,456,54,46,'archivo-black','#111','EF01CO03')+tx(580,322,456,54,46,'archivo-black','#111','EF01CO02')+tx(560,420,220,150,150,'archivo-black','#e01020','291')+tx(560,580,496,100,40,'poppins','#111','páginas de gabarito, separadas das folhas do aluno',al='l',wt=700,v='t',ex='line-height:1.12')+card(560,730,496,270,'#e01020',24)+tx(576,740,464,150,150,'archivo-black','#fff','50')+tx(576,886,464,104,40,'poppins','#fff','habilidades da BNCC Computação',wt=700,ex='line-height:1.1')+tx(24,1034,1032,118,46,'archivo-black','#a30d14','Resposta em vermelho, só para o professor',ex='line-height:1.06')+ft('#a30d14','#fff','#fff','#a30d14','archivo-black',fs=36))
# 37 unidade por dentro
h=''
for i,(n,t,s) in enumerate([(18,'Entenda','explica'),(28,'Pratique 1','treina'),(30,'Pratique 2','aprofunda'),(39,'Missão','faz no computador'),(19,'Desafio','joga e resolve')]):
    x=24+(i%3)*347;y=180+(i//3)*486;h+=C(n,x,y,338,390,.035,1.0)+card(x,y+398,338,76,CO[i],16)+tx(x+8,y+398,322,76,44,'baloo-2','#fff',t)
A['37']=('#ffe3c2',tx(24,16,1032,150,70,'baloo-2','#7a2e00','O que tem em cada uma<br>das 40 unidades?',ex='line-height:1.02')+h+card(718,666,338,474,'#7a2e00',22)+tx(730,676,314,80,46,'baloo-2','#fff','e fecha com')+tx(730,752,314,110,58,'baloo-2','#ffd166','Eu Já Sei!')+tx(730,870,314,160,170,'baloo-2','#ffd166','×40')+tx(730,1030,314,96,42,'baloo-2','#fff','unidades, 8 por ano',ex='line-height:1.02')+ft('#7a2e00','#fff','#ffd166','#7a2e00','baloo-2',fs=48))
# 38 638 + 8 números
h=''.join(C(n,24+i*260,356,252,300,.03,1.0) for i,n in enumerate([14,20,41,49]))
for i,(n,t) in enumerate([('5','livros do aluno'),('40','unidades'),('40','aulas prontas'),('50','habilidades BNCC'),('72','cartões'),('36','peças'),('20','desafios'),('291','págs. de gabarito')]):
    x=24+(i%4)*260;y=680+(i//4)*236;h+=card(x,y,252,226,['#ff2e63','#08d9d6'][(i+i//4)%2],20)+tx(x+8,y+8,236,130,112,'anton',['#fff','#101426'][(i+i//4)%2],n)+tx(x+8,y+138,236,76,33,'poppins',['#fff','#101426'][(i+i//4)%2],t,wt=700,ex='line-height:1.05')
A['38']=('#101426',tx(24,6,600,330,310,'anton','#fff','638')+tx(640,20,416,310,64,'anton','#08d9d6','páginas para dar Computação o ano todo',al='l',ex='line-height:1.12')+h+ft('#08d9d6','#101426','#ff2e63','#fff','anton',14,fs=48))
# 39 profissões
PR=[('13_1','Programadora'),('13_2','Técnico de computador'),('13_3','Piloto de drone'),('13_4','Criador de vídeos'),('13_7','Engenheira de robótica'),('13_9','Designer')]
h=''
for i,(n,t) in enumerate(PR):
    x=24+(i%3)*347;y=216+(i//3)*370;h+=card(x,y,338,358,['#ffd6e8','#d3f4ff','#fff1b8','#d9f7c9','#e6dcff','#ffe0c7'][i],22)+F(n,x+34,y+14,270,262)+tx(x+8,y+282,322,70,35,'bricolage-grotesque','#1b2550',t,ex='line-height:1.02')
A['39']=('#1b2550',tx(24,16,1032,186,78,'bricolage-grotesque','#fff','Qual destas profissões está sentada na sua sala?',ex='line-height:1.04')+h+tx(24,964,1032,84,44,'bricolage-grotesque','#ffe14d','O 5º ano descobre 6 carreiras da tecnologia na folha')+''.join(chip(24+i*347,1064,338,t,'#ffe14d','#1b2550',36,84) for i,t in enumerate(['638 páginas','50 da BNCC','40 aulas']))+ft('#ffe14d','#1b2550','#1b2550','#fff','bricolage-grotesque',fs=46))
# 40 três eixos
E3=[('Pensamento computacional','Algoritmos, repetição, decomposição, tabelas e grafos','#ff595e',18,.26),('Mundo digital','Código binário, pixels, hardware, software e memória','#1982c4',40,.24),('Cultura digital','Segurança, fontes confiáveis, autoria, respeito e IA','#6a4c93',43,.12)]
h=''
for i,(t,s,c,n,tp) in enumerate(E3):
    y=214+i*286;h+=card(24,y,1032,274,c,26)+card(24,y,130,274,'rgba(0,0,0,.22)',26)+tx(30,y,118,274,120,'lilita-one','#fff',str(i+1))+tx(178,y+12,500,120,58,'lilita-one','#fff',t,al='l',ex='line-height:1.0')+tx(178,y+142,500,128,35,'poppins','#fff',s,al='l',v='t',wt=700,ex='line-height:1.14')+C(n,700,y+14,340,246,tp,1.0,0,'border-radius:16px;')
A['40']=('#fffbea',tx(24,16,1032,186,74,'lilita-one','#111','Os 3 eixos da BNCC Computação.<br>50 habilidades. Um material.',ex='line-height:1.08')+h+tx(24,1078,1032,82,42,'lilita-one','#111','638 páginas, do 1º ao 5º ano, com gabarito')+ft('#111','#fff','#ffca3a','#111','lilita-one'))
if __name__=='__main__':run({k:(b,h,'') for k,(b,h) in A.items()},'CP',sys.argv[1:])
