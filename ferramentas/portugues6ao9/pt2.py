from pt1 import *
import random
A={}
B='bricolage-grotesque'
Y=[('6º','#BFDBFE','#1E40AF'),('7º','#BBF7D0','#166534'),('8º','#DDD6FE','#5B21B6'),('9º','#FED7AA','#9A3412')]
G=[['Conto popular','HQ','Notícia','Poema','Relato pessoal','Verbete','Regras','E-mail'],['Lenda','Crônica','Reportagem','Anúncio','Cordel','Teatro','Reclamação','Resumo'],['Suspense','Opinião','Entrevista','Resenha','Ciência','Campanha','Infográfico','Lei'],['Editorial','Ficção científica','Charge e meme','Carta aberta','Miniconto','Debate','Seminário','Redação']]
SY=[['Cp','Hq','No','Po','Rp','Ve','Re','Em'],['Le','Cr','Rt','An','Co','Te','Rc','Rs'],['Su','Op','En','Rh','Ci','Ca','In','Li'],['Ed','Fc','Me','Ct','Mi','De','Se','Rd']]
T=lambda *a,**k:tx(*a,**k)
# 16 miniconto
A['16']=('#f5f2ea',T(44,40,600,50,30,'courier-prime','#8a8374','MINICONTO',al='l',wt=700)+T(90,270,900,200,66,'courier-prime','#111','Domingo, 23h.<br>A prova ainda não existia.','line-height:1.35')+d(500,540,80,4,'background:#c22')+T(90,575,900,100,36,'poppins','#444','Este anúncio é um miniconto.<br>O seu domingo não precisa ser.',wt=500,ex='line-height:1.4')+trio(['9-63','9-17' if os.path.exists('p9-17.jpg') else '9-59','9-71'],790,228,gap=60)+F.foot('#111','#f5f2ea','#c22','#fff','courier-prime',2),LG)
# 17 invertido
inv=T(40,20,1000,330,112,'rubik-mono-one','#111','Você virou<br>o celular.','line-height:1.1')+T(60,350,960,150,46,'poppins','#111','Aula de Português também precisa<br>de um motivo para o aluno parar.',wt=700,ex='line-height:1.3')+trio(['7-57','8-29','9-43'],560,270,gap=40)
A['17']=('#ff7a00',d(0,190,1080,980,'transform:rotate(180deg)',inv)+F.foot('#111','#fff','#ff7a00','#111','rubik-mono-one',2),LG)
# 18 embaralhado
def jum(t,cs):
    random.seed(4);o=''
    for w in t.split(' '):o+='<span style="white-space:nowrap">'+''.join(f'<span style="display:inline-block;transform:rotate({random.randint(-9,9)}deg) translateY({random.randint(-7,7)}px);color:{random.choice(cs)}">{c}</span>' for c in w)+'</span> '
    return o
A['18']=('#d9ccff',T(44,46,830,300,122,'unbounded','#2a0a6b',jum('Vcoê cnosegue ler itso?',['#2a0a6b','#e4004f','#2a0a6b']),'line-height:1.25')+T(44,385,990,230,72,'unbounded','#2a0a6b',jum('Seu aulno tmabém lê.',['#2a0a6b']),wt=700)+T(44,560,990,110,64,'poppins','#e4004f','Entender é outra coisa.',wt=700)+trio(['6-35','7-23','8-9'],735,262,gap=40)+T(44,1100,992,60,32,'poppins','#2a0a6b','Interpretação em 3 níveis nas 32 unidades',wt=700,ex='background:#fff;border-radius:30px')+F.foot('#2a0a6b','#fff','#e4004f','#fff','unbounded',2),LG)
# 19 virgula
GR='substantivo adjetivo artigo numeral pronome verbo concordância frase oração período sinônimos antônimos sujeito predicado transitividade advérbio preposição conjunção prefixo sufixo figuras de linguagem objeto direto objeto indireto adjuntos aposto vocativo vozes do verbo formação de palavras coordenação conectivos modalização subordinadas pronome relativo regência crase colocação pronominal estrangeirismos variação linguística coesão '
mask="url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 520 900'><path d='M260 20C400 20 505 125 505 285C505 520 350 740 95 880C70 893 45 865 68 845C200 730 262 640 272 530C130 545 20 430 20 270C20 125 125 20 260 20Z'/></svg>\")".replace('"',"&quot;")
A['19']=('#ffe14d',d(520,210,540,930,f'-webkit-mask-image:{mask};-webkit-mask-size:100% 100%;background:#0b0b0b;padding:4px;overflow:hidden;font:700 31px/33px archivo-narrow;color:#ffe14d;text-transform:uppercase;text-align:justify;word-break:break-all',(GR.replace(' ',' · ')*3)[:2600])+T(44,40,800,150,118,'archivo-black','#0b0b0b','Aceito, obrigada.',al='l')+T(44,250,470,230,96,'archivo-black','#0b0b0b','Aceito obrigada.',al='l')+T(44,500,440,150,40,'poppins','#0b0b0b','Uma vírgula separa a gentileza do desespero.',al='l',wt=600,ex='line-height:1.25')+pg('p6-82',52,700,236,-4,S2)+pg('p7-12',270,760,236,4,S2)+F.foot('#0b0b0b','#ffe14d','#ffe14d','#0b0b0b','archivo-black',1),LG)
# 20 exame de vista
ls=[('LEU',172),('ENTENDEU',108),('INTERPRETOU',78),('LEU AS ENTRELINHAS',57),('PERCEBEU A IRONIA',46),('E AINDA JUSTIFICOU A RESPOSTA',36)]
y=205;h=''
for i,(t,s) in enumerate(ls):
    H=int(s*1.02);h+=T(120,y,840,H,s,'ultra','#111',t,'white-space:nowrap')+T(56,y,50,H,28,'poppins','#c22',str(i+1),wt=700);y+=H+14
    if i in(1,3):h+=d(110,y-8,860,6,f'background:{["","#c22","","#16803c"][i]}');y+=14
A['20']=('#dfe7ea',d(36,185,1008,680,'background:#fff;border-radius:16px;box-shadow:0 0 0 10px #c3cdd1,0 0 60px #fff')+T(44,30,820,130,60,B,'#17323b','Até qual linha a sua turma consegue ler?')+h+trio(['6-35','7-37','8-64','9-23'],888,184,gap=52)+F.foot('#17323b','#fff','#c22','#fff',B,1),LG)
# 21 tabela periodica
h=''
for c in range(4):
    x=36+c*254;h+=T(x,205,246,46,32,'dm-mono',Y[c][1],Y[c][0]+' ano',wt=500)
    for r in range(8):h+=d(x,256+r*108,246,100,f'background:{Y[c][1]};border-radius:8px')+T(x+10,260+r*108,110,92,66,B,Y[c][2],SY[c][r],al='l')+T(x+96,266+r*108,142,82,25,'poppins','#111',G[c][r],al='r',v='b',wt=600)+T(x+186,262+r*108,50,30,22,'dm-mono','#333',str(c*8+r+1),al='r',wt=500)
A['21']=('#0d1117',T(40,36,820,150,66,B,'#fff','Tabela periódica dos gêneros textuais',al='l')+h+T(40,1124,1000,44,29,'poppins','#fff','32 gêneros. Cada um com texto, gramática, redação e prova.',wt=600)+F.foot('#FED7AA','#0d1117','#0d1117','#fff',B,1),LG)
# 22 metro
s='<svg width="1080" height="1350" style="position:absolute;left:0;top:0">';h=''
for c in range(4):
    y=440+c*205;col=['#2f7de1','#19a35b','#7b46d8','#ef7a1a'][c];x=[100+i*122 for i in range(8)];u=lambda i:y-(26 if 3<=i<=5 else 0)
    s+='<polyline fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-width="17" stroke="%s" points="%s"/>'%(col,' '.join(f'{x[i]},{u(i)}' for i in range(8)))
    for i in range(8):s+=f'<circle cx="{x[i]}" cy="{u(i)}" r="15" fill="#fff" stroke="#111" stroke-width="6"/><text x="{x[i]+6}" y="{u(i)-26}" transform="rotate(-35 {x[i]+6} {u(i)-26})" font-family="{B}" font-weight="700" font-size="26" fill="#111">{G[c][i]}</text>'
    s+=f'<circle cx="38" cy="{y}" r="0"/>';h+=d(14,y-28,56,56,f'background:{col};border-radius:50%')+T(14,y-28,56,56,30,B,'#fff',Y[c][0])
s+='</svg>'
A['22']=('#fbfaf5',T(44,30,820,120,84,'archivo','#111','Próxima estação: crônica.')+T(44,150,820,50,34,'poppins','#444','4 linhas, 32 estações, 532 páginas.',wt=600)+s+h+T(40,1100,1000,52,30,'poppins','#111','Em cada estação: texto, gramática, redação, mapa mental e prova',wt=600)+F.foot('#111','#fff','#ffcc00','#111','archivo',1),LG)
# 23 caça-palavras
random.seed(11);R,Cn=10,12;g=[[None]*Cn for _ in range(R)]
def put(w,r,c,dr,dc):
    for i,q in enumerate(w):
        a,b=r+dr*i,c+dc*i;assert g[a][b] in(None,q),(w,a,b);g[a][b]=q
put('CRONICA',1,2,0,1);put('CORDEL',3,0,1,0);put('MEME',8,5,0,1);put('LENDA',3,10,1,0);put('POEMA',5,3,0,1);put('CARTA',3,3,0,1)
for r in range(R):
    for c in range(Cn):g[r][c]=g[r][c] or random.choice('BFGHJLNPQSTUVXZ')
h=''.join(T(28+c*86,275+r*77,82,74,56,'courier-prime','#111',g[r][c],wt=700) for r in range(R) for c in range(Cn))
A['23']=('#ff6fb0',T(44,30,820,215,72,'syne','#111','A primeira palavra que você achar é a aula de segunda.','line-height:1.05')+d(192,350,618,82,'border:7px solid #fff;border-radius:44px')+h+T(44,1070,992,74,36,'poppins','#fff','São 6 gêneros escondidos aqui. No material, são 32.',wt=700,ex='background:#111;border-radius:37px')+F.foot('#111','#fff','#ff6fb0','#111',B,1),LG)
# 24 cruzadinha
cell={}
def w_(w,r,c,dr,dc):
    for i,q in enumerate(w):cell[(r+dr*i,c+dc*i)]=q
w_('DESCANSO',4,0,0,1);res=[(4,i) for i in range(8)]
w_('CORDEL',1,0,1,0);w_('CRASE',1,2,1,0);w_('CHARGE',2,4,1,0);w_('POEMA',3,7,1,0)
assert cell[(4,0)]=='D' and cell[(4,2)]=='S' and cell[(4,4)]=='A' and cell[(4,7)]=='O'
h=''
for (r,c),q in cell.items():
    x,y=80+c*116,300+(r-1)*112;blank=r==4 and c in(1,3,5,6)
    h+=d(x,y,110,106,f'background:{"#ffd21f" if r==4 else "#fff"};border-radius:10px')+(T(x,y,110,106,74,'moderustic','#0a4b4d',q) if not blank else '')
h+=d(34,300+3*112+35,0,0,'border-left:30px solid #ffd21f;border-top:18px solid transparent;border-bottom:18px solid transparent')
A['24']=('#0a6b6e',T(44,34,820,230,58,'moderustic','#fff','8 letras: o que toda professora de Português queria no domingo.','line-height:1.12')+h+T(44,1095,992,60,33,'poppins','#fff','Pista: material pronto ajuda bastante.',wt=600)+F.foot('#ffd21f','#0a3b3d','#0a3b3d','#fff','moderustic',2),LG)
# 25 teclado
def key(x,y,w,h,t,s=70,bg='#fafafa',fg='#222',r=26):return d(x,y,w,h,f'background:linear-gradient(#fff,{bg});border-radius:{r}px;box-shadow:0 {h//14}px 0 #9aa0ab,0 {h//9}px 26px rgba(0,0,0,.5)')+T(x,y,w,h,s,B,fg,t)
A['25']=('#2b2f3a',key(-70,300,230,220,'P')+key(180,300,230,220,'Ç')+key(180,545,230,220,'~')+key(-70,545,230,220,'L')+d(430,290,470,480,'background:linear-gradient(#ff6a55,#e2281a);border-radius:44px;box-shadow:0 36px 0 #8f130a,0 60px 50px rgba(0,0,0,.6)')+T(430,290,470,480,420,'courier-prime','#fff','à',wt=700)+key(930,300,230,220,'M')+key(930,545,230,220,'?')+T(44,36,820,210,82,B,'#fff','Esta tecla assusta o 9º ano inteiro.','line-height:1.05')+trio(['9-52','9-53','9-57'],862,200,gap=60)+F.foot('#e2281a','#fff','#fff','#e2281a',B,1),LG)
# 26 blackout
txt='Prezados, informamos que *a *professora responsável pelo relatório trimestral *de *Português deverá comparecer à sala dois com a planilha atualizada e o formulário azul, e que ninguém *abriu *o *arquivo enviado na terça. Pedimos que cada setor confira o anexo, assine, digitalize e, se possível, reenvie. Quem já *imprimiu as cópias deve carimbar todas *e aguardar o retorno da comissão, que *foi convocada para a próxima reunião sobre a reunião anterior, com pauta aberta e sem previsão para *viver.'
bl=' '.join(f'<span style="background:#fff;outline:5px solid #d81e1e;padding:0 6px;font-weight:700;position:relative;z-index:2">{w[1:]}</span>' if w[0]=='*' else f'<span style="background:#0c0c0c;color:#0c0c0c;box-shadow:0 0 0 4px #0c0c0c">{w}</span>' for w in txt.split(' '))
A['26']=('#eee9dc',T(44,34,820,150,58,'old-standard-tt','#111','Escondemos um poema no comunicado da reunião.','line-height:1.08',al='l')+d(44,215,992,700,'overflow:hidden',f'<div style="font:400 42px/63px old-standard-tt;color:#111;text-align:justify">{bl}</div>')+T(44,945,992,60,37,'poppins','#d81e1e','Leia só o que ficou em vermelho.',wt=700)+T(44,1010,992,130,40,'old-standard-tt','#111','O material pronto faz a parte chata.<br>Você fica com a poesia.',ex='line-height:1.25')+F.foot('#0c0c0c','#fff','#d81e1e','#fff','old-standard-tt',1),LG)
# 27 caneta vermelha
def rd(x,y,w,h=70,r=-3):return d(x,y,w,h,f'border:6px solid #d3131b;border-radius:50%;transform:rotate({r}deg)')
R2='nanum-pen-script'
A['27']=('#fdfdf8',d(0,0,1080,1170,'background:repeating-linear-gradient(transparent 0 118px,#a9c7ea 118px 121px);background-position:0 151px')+d(110,0,4,1170,'background:#f0a0a0')+T(44,30,820,130,58,B,'#d3131b','A caneta vermelha achou 3 erros. Faltam 3.','background:#fdfdf8')+''.join(T(140,182+i*121,900,88,82,'reenie-beanie','#1c2f7a',t,al='l',ex='white-space:nowrap') for i,t in enumerate(['Concerteza eu fis o texto, prof.','Derrepente a luz acabou, mais eu','continuei no escuro. Agente','vamos entregar amanhã cedo.']))+rd(128,188,330,82)+T(170,268,330,50,50,R2,'#d3131b','com certeza')+rd(562,188,92,82)+T(560,268,120,50,50,R2,'#d3131b','fiz')+rd(126,309,338,82)+T(170,389,300,50,50,R2,'#d3131b','de repente')+trio(['6-26','6-40','7-68'],705,300,gap=24)+F.foot('#1c2f7a','#fff','#d3131b','#fff',B,1),LG)
# 28 classificados
def cl(x,y,w,h,t,b,f,s=46,inv=0):
    fg,bg=('#f3ecd9','#141414') if inv else('#141414','transparent')
    return d(x,y,w,h,f'border:3px solid #141414;background:{bg}')+T(x+10,y+8,w-20,int(s*1.25),s,f,fg,t)+T(x+16,y+12+int(s*1.25),w-32,h-24-int(s*1.25),29,'old-standard-tt',fg,b,ex='line-height:1.18')
A['28']=('#f3ecd9',T(44,34,820,96,78,'abril-fatface','#141414','Classificados')+T(44,130,820,44,30,'old-standard-tt','#141414','CADERNO DE GRAMÁTICA · EDIÇÃO DA SALA DOS PROFESSORES',wt=700)+d(36,186,1008,6,'background:#141414')
 +cl(36,206,494,190,'PROCURA-SE','Vírgula. Sumiu entre “Vamos comer” e “gente”. É urgente.','ultra',42)+cl(550,206,494,190,'DOA-SE','Mesóclise em ótimo estado. <span style="white-space:nowrap">Dar-se-á</span> a quem vier buscar.','limelight',50)
 +cl(36,412,320,250,'VENDE-SE','Cama para casal de madeira. O casal não vai junto.','abril-fatface',46)+cl(372,412,320,250,'ALUGA-SE','Sujeito oculto. Ninguém viu, mas ele está lá.','playfair-display',46,1)+cl(708,412,336,250,'CONTRATA-SE','Verbo de ação. Verbos de ligação: não ligar.','archivo-narrow',48)
 +d(36,680,1008,470,'border:10px double #141414;background:#fff8e6')+T(360,700,660,70,56,'abril-fatface','#a3161b','JÁ PODE IMPRIMIR')+T(362,775,656,100,58,'abril-fatface','#141414','Português 6º ao 9º Ano',ex='white-space:nowrap')+T(372,885,640,240,39,'old-standard-tt','#141414','532 páginas em 4 cadernos, com 32 gêneros, 32 provas prontas, mapas mentais e gabarito comentado.',ex='line-height:1.25',wt=700)+pg('p9-1',70,716,276,-3,S2)+F.foot('#141414','#f3ecd9','#a3161b','#fff','abril-fatface',1),LG)
# 29 procurada
A['29']=('radial-gradient(#ecd3a0,#c79a58)',d(30,24,1020,1126,'border:8px solid #3a1d0a;border-radius:6px')+T(60,40,800,150,130,'rye','#3a1d0a','PROCURADA')+T(60,190,960,60,40,'poppins','#3a1d0a','Vista pela última vez antes de palavra feminina',wt=700)+d(290,270,500,420,'background:#f7ead0;border:8px solid #3a1d0a')+T(290,250,500,420,420,'ultra','#3a1d0a','à')+T(60,700,960,90,86,'rye','#8c1b12','A CRASE')+T(60,795,600,190,38,'poppins','#3a1d0a','Costuma sumir em:<br>“às vezes”, “à noite”<br>e “à vontade”.',al='l',wt=600,ex='line-height:1.35;left:86px')+T(86,990,520,130,44,'rye','#3a1d0a','Recompensa: um 9º ano que acerta',al='l')+pg('p9-52',590,808,215,-4,S2)+pg('p9-57',812,808,215,4,S2)+F.foot('#3a1d0a','#ecd3a0','#8c1b12','#fff','rye',2),LG)
# 30 vossa merce
rows=[('Vossa mercê','unifrakturmaguntia','#efe2c2','#2d1a08',112),('vosmecê','playfair-display','#e8b04a','#3b1c00',124),('você','caveat-brush','#e8623a','#fff',140),('cê','permanent-marker','#b81f6b','#fff',130),('vc','press-start-2p','#1b1464','#7dffea',104)]
h='';y=0
for t,f,bg,fg,s in rows:h+=d(0,y,1080,152,f'background:{bg}')+T(44,y+4,1000 if y else 800,144,s,f,fg,t,al='l',ex='white-space:nowrap');y+=152
A['30']=('#0d0a35',h+T(44,785,540,240,64,B,'#fff','Uma palavra viajou séculos para caber em 2 letras.',al='l',ex='line-height:1.08')+T(44,1040,540,100,34,'poppins','#7dffea','Variação linguística, no caderno do 9º ano',al='l',wt=600,ex='line-height:1.25')+pg('p9-94',612,800,218,-3,S2)+pg('p9-40',838,800,218,3,S2)+F.foot('#7dffea','#0d0a35','#0d0a35','#7dffea',B,1),LG)
# 31 quatro fontes
q=[('“Posso ir ao banheiro?”','chewy'),('“Foi ele que começou!”','covered-by-your-grace'),('“Ninguém me entende.”','unifrakturmaguntia'),('“Já sou praticamente adulto.”','bodoni-moda')]
h=''
for i,(t,f) in enumerate(q):
    y=236+i*234;h+=d(0,y,1080,234,f'background:{Y[i][1]}')+T(36,y+18,200,46,30,'poppins','#fff',Y[i][0]+' ano',f'background:{Y[i][2]};border-radius:23px',wt=700)+T(36,y+72,790,150,86,f,Y[i][2],t,al='l')+pg(f'p{i+6}-1',880,y+10,150,3,S2)
A['31']=('#fff',T(44,34,820,170,68,B,'#111','Cada ano fala uma língua.','white-space:nowrap')+h+F.foot('#111','#fff','#ffcf33','#111',B,1),LG)
# 32 emojis
em=[('👴','🌳','💰','🐴'),('🛗','7️⃣','🔑','😱'),('📱','🥊','📖','🪗'),('🤖','🌱','🚀','🥹'),('🎂','🔍','🐱','🎭')]
h=''
for i,e in enumerate(em):h+=d(50,258+i*142,980,128,'background:#fff;border-radius:64px')+T(74,258+i*142,70,128,54,'gasoek-one','#4a1fff',str(i+1))+d(160,258+i*142,840,128,'display:flex;justify-content:space-around;align-items:center;font:82px Noto Color Emoji',' '.join(f'<span>{q}</span>' for q in e))
A['32']=('#4a1fff',T(44,30,820,195,76,'gasoek-one','#fff','Qual é o gênero textual? Só vale emoji.','line-height:1.06')+h+T(60,985,960,120,33,'poppins','#fff','Respostas: 1 conto popular · 2 suspense · 3 cordel<br>4 ficção científica · 5 texto teatral',wt=600,ex='transform:rotate(180deg);line-height:1.4')+T(60,1105,960,50,32,'poppins','#ffe14d','Os cinco textos estão no material',wt=700)+F.foot('#ffe14d','#1c0a70','#1c0a70','#fff','gasoek-one',1),LG)
# 33 lente
par='Ler não é<br>passar o olho.<br>É entender<br>o que o texto<br>diz e esconde.'
L=lambda ex:d(50,40,1020,760,ex,f'<div style="font:700 122px/145px fraunces;color:#1d1d1b;white-space:nowrap">{par}</div>')
A['33']=('#e9e4d8','<div style="position:absolute;left:0;top:0;width:1080px;height:1350px">'+L('filter:blur(9px);opacity:.75')+'</div>'+d(0,0,1080,1350,'clip-path:circle(292px at 482px 402px)',d(0,0,1080,1350,'background:#fffdf6')+L(''))+d(168,88,628,628,'border:22px solid #1f4fd6;border-radius:50%;box-shadow:0 20px 40px rgba(0,0,0,.35)')+d(705,612,220,50,'background:#1f4fd6;border-radius:25px;transform:rotate(45deg);transform-origin:0 0')+T(44,850,430,290,46,'fraunces','#1f4fd6','Interpretação em 3 níveis: achar no texto, juntar as pistas e opinar.',al='l',ex='line-height:1.18')+pg('p7-23',500,840,212,-3,S2)+pg('p8-9',760,840,212,3,S2)+F.foot('#1f4fd6','#fff','#fff','#1f4fd6','fraunces',1),LG)
# 34 resgate
random.seed(8);fs=['anton','ultra','playfair-display','bowlby-one','special-elite','abril-fatface','archivo-black','limelight','alfa-slab-one','bebas-neue','rubik-mono-one','titan-one'];pal=[('#fff','#111'),('#111','#fff'),('#e02424','#fff'),('#ffd21f','#111'),('#1b62c9','#fff'),('#f3e6c8','#7a1010'),('#1f8a4c','#fff'),('#ff9ac0','#111')]
def res(t,s):
    o=''
    for w in t.split(' '):
        o+='<span style="white-space:nowrap;margin:0 13px">'
        for c in w:
            b,f=random.choice(pal);ft=random.choice(fs);o+=f'<span style="display:inline-block;background:{b};color:{f};font-family:{ft};font-size:{int(s*random.uniform(.85,1.15))}px;line-height:1.1;padding:4px 11px;margin:5px 1px;transform:rotate({random.randint(-8,8)}deg);box-shadow:0 5px 9px rgba(0,0,0,.35)">{c}</span>'
        o+='</span> '
    return o
A['34']=('linear-gradient(135deg,#cfcabd,#ece8dc 40%,#c6c0b1 60%,#e6e1d4)',d(20,150,1040,600,'text-align:center',res('PROFESSORA, ESTAMOS COM SUAS VÍRGULAS.',88))+T(44,40,820,90,40,'special-elite','#111','(bilhete encontrado na sala do 7º ano)')+T(44,740,440,370,46,'special-elite','#111','Para ter todas de volta, trabalhe pontuação com a turma. Traga as páginas certas.',al='l',ex='line-height:1.25')+pg('p7-12',520,760,250,-4,S2)+pg('p6-82',790,770,250,4,S2)+F.foot('#111','#fff','#e02424','#fff','special-elite',2),LG)
# 35 lombadas
sp=[('A professora','#c8402f','#fff','abril-fatface',980,90),('que não levou','#efe3c8','#2a2a2a','courier-prime',900,72),('trabalho para casa','#1f5d50','#ffe9b0','limelight',1000,92),('dormiu cedo','#f0b429','#26190a','bowlby-one',860,82),('e riu à toa','#2b2350','#ffb3d1','shrikhand',940,96)]
h='';y=250
for i,(t,b,f,ft,w,H) in enumerate(sp):
    x=[50,110,40,140,80][i];h+=d(x,y,w,H,f'background:linear-gradient(rgba(255,255,255,.22),transparent 25%,rgba(0,0,0,.28)),{b};border-radius:10px 5px 5px 10px;box-shadow:0 8px 10px rgba(0,0,0,.3)')+d(x+34,y,8,H,f'background:{f};opacity:.6')+d(x+w-50,y,8,H,f'background:{f};opacity:.6')+T(x+60,y,w-130,H,int(H*.66),ft,f,t,'white-space:nowrap');y+=H
for i in range(4):
    x=[70,100,60,90][i];h+=d(x,y,930,66,f'background:linear-gradient(rgba(255,255,255,.5),transparent 30%,rgba(0,0,0,.18)),{Y[i][1]};border-radius:10px 5px 5px 10px;box-shadow:0 8px 10px rgba(0,0,0,.25)')+T(x+40,y,850,66,36,B,Y[i][2],f'Português · Caderno do {Y[i][0]} ano · 133 páginas','white-space:nowrap');y+=66
A['35']=('#ddb892',d(0,y,1080,1350-y,'background:linear-gradient(#7a4a2a,#5a3219)')+T(44,40,820,170,70,'abril-fatface','#3a1d0a','Leia as lombadas de cima para baixo.')+h+T(44,y+35,992,120,42,'poppins','#fff','Quatro cadernos prontos fazem<br>diferença em qualquer estante.',wt=600,ex='line-height:1.3')+F.foot('#3a1d0a','#ffe9d0','#f0b429','#26190a','abril-fatface',1),LG)
# 36 bula
bu=[('PARA QUE SERVE','Aulas de Português do 6º ao 9º ano, com texto, gramática e redação sempre juntos.'),('COMO USAR','Uma unidade por vez, impressa ou editada no PowerPoint. São 8 por ano.'),('O QUE VEM NA CAIXA','4 cadernos, 32 gêneros, 32 provas, 32 mapas mentais e 32 atividades adaptadas.'),('REAÇÕES ESPERADAS','Domingo livre e turma participando.'),('NÃO INDICADO','Para quem faz questão de montar prova à meia-noite.')]
h='';y=300
for t,b in bu:h+=T(80,y,560,44,33,'archivo-narrow','#0a7a52',t,al='l',wt=700)+T(80,y+44,560,118,33,'archivo-narrow','#222',b,al='l',v='t',wt=500,ex='line-height:1.2');y+=[168,168,168,130,0][[a for a,_ in bu].index(t)]
A['36']=('#0a7a52',d(40,30,1000,1118,'background:linear-gradient(90deg,#fff 0 33%,#f0f0ee 33.2%,#fff 36% 66%,#efefec 66.2%,#fff 69%);box-shadow:0 14px 30px rgba(0,0,0,.35)')+T(80,50,740,130,72,'archivo','#111','Leia a bula antes da aula de segunda.',al='l',ex='line-height:1.04')+T(80,195,900,70,40,'archivo-narrow','#fff','PORTUGUÊS 6º AO 9º ANO · 532 PÁGINAS','background:#0a7a52;padding:0 16px;box-sizing:border-box',wt=700)+h+pg('p8-16',710,300,272,3,S2)+pg('p7-17',715,732,272,-3,S2)+F.foot('#fff','#0a7a52','#0a7a52','#fff','archivo',3),LG)
# 37 analise sintatica
an=[('A professora do 9º ano','sujeito simples','#ffd21f'),('finalmente','adjunto adverbial de tempo','#ff8fb8'),('dormiu','verbo intransitivo','#7dffb0'),('no domingo.','adjunto adverbial de tempo','#8fd0ff')]
h='';y=200
for i,(t,l,c) in enumerate(an):
    h+=T(60,y,960,108,[92,104,104,104][i],'libre-baskerville','#fff',t,al='l',ex='white-space:nowrap')+d(60,y+112,[930,560,400,580][i],22,f'border:5px solid {c};border-top:0')+T(60,y+138,900,42,33,'dm-mono',c,l,al='l',wt=500);y+=192
A['37']=('#12352b',T(60,50,780,110,46,B,'#fff','Análise sintática de um milagre:',al='l')+h+T(60,985,600,150,44,B,'#ffd21f','Complemento da frase: 532 páginas prontas.',al='l',ex='line-height:1.15')+pg('p7-17' if 0 else 'p9-12',680,895,176,-3,S2)+pg('p8-117',868,895,176,3,S2)+F.foot('#ffd21f','#12352b','#12352b','#fff',B,1),LG)
# 38 só
so=lambda a,b,c:f'{a}<span style="color:#ff3b1f">{b}</span>{c}'
ln=[(so('','Só',' ela corrigiu a prova.'),'Ninguém ajudou.'),(so('Ela ','só',' corrigiu a prova.'),'Não fez mais nada o dia todo.'),(so('Ela corrigiu ','só',' a prova.'),'Os cadernos ficaram para depois.')]
h=''
for i,(a,b) in enumerate(ln):
    y=190+i*205;h+=d(0,y,1080,197,f'background:{["#fff","#eef0f4","#fff"][i]}')+T(40,y+8,1000,122,122,'big-shoulders-display','#111',a,al='l',ex='white-space:nowrap')+T(42,y+128,1000,52,38,'poppins','#555',b,al='l',wt=600)
A['38']=('#ffd9cf',T(44,30,820,140,64,'big-shoulders-display','#111','Uma palavrinha muda de lugar. A história muda inteira.',al='l')+h+trio(['8-24','6-49','7-37','8-9'],845,206,gap=34)+F.foot('#ff3b1f','#fff','#111','#fff','big-shoulders-display',1),LG)
# 39 mosaico
from PIL import ImageDraw,ImageFont,ImageChops
from fontTools.ttLib import TTFont
if not os.path.exists('w/ab.ttf'):
    q=TTFont(f'{FD}/archivo-black/files/archivo-black-latin-400-normal.woff2');q.flavor=None;q.save('w/ab.ttf')
M=Image.open('mosaico.jpg').convert('RGB');m=Image.new('L',M.size,0);D=ImageDraw.Draw(m);D.text((1064,960),'Ç',font=ImageFont.truetype('w/ab.ttf',1800),fill=255,anchor='mm')
M=Image.composite(ImageChops.multiply(M,Image.new('RGB',M.size,'#ff4a80')),ImageChops.multiply(M,Image.new('RGB',M.size,'#8c97c8')),m);M.save('mos2.jpg',quality=94)
A['39']=('#101426',d(8,190,1064,972,'','<img src="mos2.jpg" style="width:1064px;height:972px">')+T(40,24,830,158,64,'dela-gothic-one','#fff','Pode contar: são 532 páginas nesta imagem.','line-height:1.1')+F.foot('#ff2f6d','#fff','#101426','#fff',B,1),LG)
if __name__=='__main__':run(A,'PU',sys.argv[1:])
