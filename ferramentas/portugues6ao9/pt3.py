from eng import *
import eng
A={}
Y=[('6º','#BFDBFE','#1E40AF','#2f7de1'),('7º','#BBF7D0','#166534','#19a35b'),('8º','#DDD6FE','#5B21B6','#7b46d8'),('9º','#FED7AA','#9A3412','#ef7a1a')]
G=[['Conto popular','História em quadrinhos','Notícia','Poema','Relato pessoal','Verbete','Regras e estatuto','E-mail e mensagem'],['Mito e lenda','Crônica','Reportagem','Anúncio','Cordel','Texto teatral','Carta de reclamação','Resumo'],['Conto de suspense','Artigo de opinião','Entrevista','Resenha','Divulgação científica','Campanha social','Infográfico','Texto de lei'],['Editorial','Ficção científica','Charge e meme','Carta aberta','Miniconto','Debate','Seminário','Dissertação']]
R=[['Substantivo','Adjetivo','Artigo e numeral','Pronome','Verbo','Concordância','Frase, oração e período','Sinônimos e antônimos'],['Sujeito e predicado','Transitividade','Advérbio','Preposição','Conjunção','Prefixo e sufixo','Concordância verbal','Figuras de linguagem'],['Objeto direto e indireto','Adjuntos','Aposto e vocativo','Vozes do verbo','Formação de palavras','Coordenação','Conectivos e coesão','Modalização'],['Orações subordinadas','Pronome relativo','Regência','Crase','Colocação pronominal','Estrangeirismos','Variação linguística','Coesão']]
LG=''
def ft(bg,fg,cta,cfg,f='poppins',sub='532 páginas · PDF + PowerPoint · BNCC'):
    return d(0,1160,1080,190,f'background:{bg};z-index:5')+f'<div id=lg style="position:absolute;left:36px;top:1200px;background:#fff;border-radius:18px;padding:12px 14px;z-index:9;line-height:0"><img src="logo.png" style="height:82px"></div>'+'<div style="position:absolute;z-index:6;left:0;top:0">'+tx(236,1188,536,68,46,f,fg,'Português 6º ao 9º Ano','white-space:nowrap',al='l')+tx(236,1262,540,50,24,'poppins',fg,sub,al='l',wt=500)+'</div><div style="position:absolute;right:36px;top:1160px;height:190px;display:flex;align-items:center;z-index:7">'+btn(cta,cfg,'poppins',27,ex='padding:20px 24px')+'</div>'
def H(n,x,y,w,ex=''):return im(f'hi/h{n}.jpg',x,y,w,round(w*1.414),0,'box-shadow:0 10px 28px rgba(0,0,0,.35);'+ex)
def chip(x,y,w,t,bg,fg,s=27,h=52,f='poppins',r=26):return tx(x,y,w,h,s,f,fg,t,f'background:{bg};border-radius:{r}px;padding:0 14px;box-sizing:border-box',wt=max([q for q in FN[f] if int(q)<=700],key=int))
def ul(x,y,w,it,s,c,f='poppins',step=None,mk='•',mc=None,wt=600):
    step=step or int(s*1.5);return ''.join(tx(x,y+i*step,w,step,s,f,c,f'<span style="color:{mc or c}">{mk}</span> {t}' if mk else t,al='l',wt=wt) for i,t in enumerate(it))
# 41 escada
h=''
for i in range(4):
    x=32+i*256;y=[540,430,320,210][i];h+=d(x,y,248,950+190-y,f'background:{Y[i][1]};border-top:12px solid #fff')+tx(x+14,y+22,220,52,44,'archivo-black',Y[i][2],Y[i][0]+' ano',al='l')+tx(x+14,y+76,220,36,26,'poppins','#111','133 páginas',al='l',wt=700)+''.join(tx(x+14,y+124+j*55,224,52,25,'poppins','#111','• '+t,al='l',wt=600,ex='line-height:1.02') for j,t in enumerate(R[i]))
A['41']=('#1e1650',tx(32,30,1016,150,72,'archivo-black','#fff','Gramática do 6º ao 9º, <span style="color:#ffd21f">ano por ano</span>','line-height:1.05',al='l')+tx(32,196,500,170,170,'archivo-black','#ffd21f','532',al='l')+tx(32,360,250,60,46,'archivo-black','#fff','páginas',al='l')+h+H('9-52',810,794,228)+H('8-63',582,886,172)+ft('#fff','#1e1650','#ffd21f','#111','archivo-black'),LG)
# 42 painel de aeroporto
h=d(30,150,1020,440,'background:#15181d;border-radius:18px;border:6px solid #3a3f47')
for j,(t,x,w) in enumerate([('TURMA',60,190),('CADERNO',270,250),('GÊNEROS',540,190),('SITUAÇÃO',760,270)]):h+=tx(x,166,w,40,24,'dm-mono','#8f98a3',t,al='l',wt=500)
for i in range(4):
    y=212+i*92
    for t,x,w,c in [(Y[i][0]+' ANO',60,190,'#ffd21f'),('133 PÁG.',270,250,'#fff'),('8',540,190,'#fff'),('PRONTO',760,270,'#58e08a')]:h+=d(x-8,y,w-8 if x<700 else w,80,'background:#23272e;border-radius:6px')+tx(x+6,y,w-24,80,50,'jetbrains-mono',c,t,al='l')
A['42']=('#e9edf1',tx(30,28,1020,110,50,'archivo','#15181d','Português: próximas aulas, já prontas')+h+''.join(H(n,x,632,328) for n,x in [('6-21',24),('7-63',376),('9-52',728)])+ft('#15181d','#fff','#ffd21f','#111','archivo'),LG)
# 43 duas paginas gigantes
A['43']=('#ff5a36',tx(30,14,380,186,176,'anton','#fff','532',al='l')+tx(420,34,630,150,62,'anton','#1d0a04','PÁGINAS PRONTAS DE PORTUGUÊS','line-height:1.12',al='l')+H('7-21',28,205,502)+H('7-22',550,205,502)+''.join(chip(28+(k%3)*345,938+(k//3)*68,334,t,'#fff','#b02c10',27,58) for k,t in enumerate(['32 textos','32 provas','32 mapas mentais','32 jogos e oralidade','32 oficinas de escrita','32 adaptadas']))+tx(28,1082,1024,60,33,'poppins','#fff','4 cadernos, um para cada ano, com gabarito comentado',wt=700)+ft('#1d0a04','#fff','#ff5a36','#fff','anton'),LG)
# 44 6º ano
def un(i,x,y,w,step,s1=27,s2=23,c='#111'):
    return ''.join(d(x,y+j*step+6,46,46,f'background:{Y[i][3]};border-radius:50%')+tx(x,y+j*step+6,46,46,26,'poppins','#fff',str(j+1),wt=700)+tx(x+58,y+j*step,w-58,int(s1*1.25),s1,'poppins',c,G[i][j],al='l',wt=700)+tx(x+58,y+j*step+int(s1*1.25),w-58,int(s2*1.5),s2,'poppins',c,R[i][j],al='l',wt=500) for j in range(8))
A['44']=(Y[0][1],tx(36,24,1008,110,82,'bricolage-grotesque',Y[0][2],'O que o 6º ano vai trabalhar',al='l')+un(0,36,160,372,96)+tx(36,945,372,120,130,'bricolage-grotesque',Y[0][2],'133',al='l')+tx(36,1066,372,60,40,'bricolage-grotesque',Y[0][2],'páginas só do 6º',al='l')+H('6-7',424,150,628,'')+tx(424,1050,628,86,32,'poppins','#111','Texto, interpretação, gramática e redação em cada unidade',wt=600,ex='line-height:1.2')+ft(Y[0][2],'#fff','#ffd21f','#111','bricolage-grotesque'),LG)
# 45 7º ano
A['45']=('#0f5132',tx(36,20,1008,90,70,'gasoek-one','#BBF7D0','7º ano: 8 unidades, 133 páginas')+H('7-63',36,122,494)+H('7-108',550,122,494)+d(36,838,1008,304,'background:#fff;border-radius:20px')+''.join(tx(58+(j//4)*500,850+(j%4)*70,470,40,29,'poppins','#0f5132',f'{j+1}. {G[1][j]}',al='l',wt=700)+tx(92+(j//4)*500,886+(j%4)*70,440,30,23,'poppins','#333',R[1][j],al='l',wt=500) for j in range(8))+ft('#BBF7D0','#0f5132','#0f5132','#fff','gasoek-one'),LG)
# 46 8º ano
h=''.join(d(36,150+j*58,1008,54,f'background:{"#fff" if j%2 else "#efeaff"}')+tx(50,150+j*58,60,54,30,'archivo-black',Y[2][3],str(j+1))+tx(124,150+j*58,440,54,31,'poppins','#111',G[2][j],al='l',wt=700)+tx(580,150+j*58,450,54,29,'poppins','#5B21B6',R[2][j],al='l',wt=600) for j in range(8))
A['46']=(Y[2][3],tx(36,18,1008,80,66,'archivo-black','#fff','O 8º ano inteiro, resolvido')+tx(124,100,440,44,27,'poppins','#fff','GÊNERO DA UNIDADE',al='l',wt=700)+tx(580,100,450,44,27,'poppins','#fff','GRAMÁTICA',al='l',wt=700)+h+''.join(H(n,x,652,328) for n,x in [('8-63',24),('8-16',376),('8-91',728)])+ft('#2b0f63','#fff','#DDD6FE','#2b0f63','archivo-black'),LG)
# 47 9º ano
s=lambda j,x,y,al:tx(x,y,232,64,29,'fraunces','#9A3412',G[3][j],al=al,v='b',ex='line-height:1.02')+tx(x,y+68,232,62,24,'poppins','#333',R[3][j],al=al,v='t',wt=600,ex='line-height:1.12')
A['47']=('#fff3e4',tx(36,18,1008,130,64,'fraunces','#9A3412','9º ano: crase, regência, coesão e redação em 133 páginas','line-height:1.04')+''.join(s(j,16,170+j*200,'r') for j in range(4))+''.join(s(j,832,170+(j-4)*200,'l') for j in range(4,8))+H('9-52',264,166,552)+''.join(chip(40+k*336,976,328,t,'#ef7a1a','#fff',27,62) for k,t in enumerate(['8 provas prontas','8 mapas mentais','8 oficinas de escrita']))+tx(24,1050,1032,86,30,'poppins','#111','Mais avaliação diagnóstica, simulado e gabarito comentado',wt=600)+ft('#9A3412','#fff','#FED7AA','#9A3412','fraunces'),LG)
# 48 unidade inteira
h='';nm=['Abertura','Gênero','Leitura','Interpretação','Interpretação','Gramática','Praticando','Ortografia','Planejar','Escrever','Jogo','Mapa mental','Prova','Adaptada']
for j in range(15):
    x=26+(j%5)*207;y=132+(j//5)*330
    if j<14:h+=H(f'9-{47+j}',x,y,200)+tx(x,y+286,200,36,24,'poppins','#0b2a4a',nm[j],wt=700)
    else:h+=d(x,y,200,283,'background:#0b2a4a;border-radius:12px')+tx(x+8,y+12,184,150,110,'bebas-neue','#ffd21f','×32')+tx(x+8,y+165,184,100,34,'poppins','#fff','unidades iguais a esta',wt=700)
A['48']=('#9bd7ff',tx(30,20,1020,100,72,'bebas-neue','#0b2a4a','Uma unidade por dentro: 14 páginas prontas')+h+ft('#0b2a4a','#fff','#ffd21f','#111','bebas-neue'),LG)
# 49 provas
A['49']=('#ffd21f',H('7-115',28,28,650)+tx(28,960,650,170,38,'poppins','#111','Texto, questões e valor de 10 pontos. É só imprimir e aplicar.',wt=700,ex='line-height:1.25')+tx(700,24,360,280,260,'anton','#111','32')+tx(700,310,360,150,74,'anton','#111','PROVAS PRONTAS','line-height:1.1')+''.join(d(704,490+k*158,348,146,'background:#111;border-radius:18px')+tx(716,494+k*158,84,138,84,'anton','#ffd21f',a)+tx(806,494+k*158,238,138,29,'poppins','#fff',b,al='l',wt=600) for k,(a,b) in enumerate([('4','avaliações diagnósticas'),('4','simulados finais'),('4','cadernos, um por ano'),('✓' if 0 else '1','gabarito comentado por ano')]))+ft('#111','#fff','#ffd21f','#111','anton'),LG)
# 50 mapas mentais
A['50']=('#12a594',tx(36,18,1008,130,84,'chewy','#fff','32 mapas mentais<br>para revisar a matéria','line-height:1.02')+H('9-114',28,162,502)+H('8-16',550,162,502)+tx(36,888,1008,60,42,'chewy','#06372f','Um para cada gênero, já com a gramática da unidade')+''.join(chip(28+(k%4)*258,962+(k//4)*62,250,t,'#fff','#0a6b5f',23,54) for k,t in enumerate(['Conto popular','Crônica','Cordel','Entrevista','Resenha','Infográfico','Charge e meme','Editorial']))+tx(36,1088,1008,52,29,'poppins','#fff','e mais 24 gêneros do 6º ao 9º ano',wt=700)+ft('#06372f','#fff','#ffd21f','#111','chewy'),LG)
# 51 crase
A['51']=('#e0218a',tx(36,16,1008,120,92,'titan-one','#fff','Crase explicada e treinada')+H('9-52',28,150,502)+H('9-57',550,150,502)+chip(130,874,300,'Explica e pratica','#fff','#a5105f',28,56)+chip(650,874,300,'Joga a trilha','#fff','#a5105f',28,56)+tx(36,942,1008,48,33,'poppins','#fff','Também no caderno do 9º ano:',wt=700)+''.join(chip(28+(k%3)*345,996+(k//3)*68,334,t,'#7d0a47','#fff',25,60) for k,t in enumerate(['Regência','Pronome relativo','Orações subordinadas','Colocação pronominal','Variação linguística','Coesão']))+ft('#fff','#a5105f','#e0218a','#fff','titan-one'),LG)
# 52 gramatica lista + 3 paginas
h=''
for i in range(4):
    x=24+i*260;h+=d(x,142,252,458,'background:#fff;border-radius:14px')+tx(x,146,252,52,36,'archivo-black',Y[i][3],Y[i][0]+' ano')+''.join(tx(x+12,200+j*49,234,47,24,'poppins','#111',t,al='l',wt=600,ex='line-height:1.0') for j,t in enumerate(R[i]))
A['52']=('#143d8c',tx(24,18,1032,110,64,'archivo-black','#fff','32 conteúdos de gramática','')+h+''.join(H(n,x,646,328) for n,x in [('6-10',24),('7-108',376),('8-94',728)])+ft('#fff','#143d8c','#143d8c','#fff','archivo-black'),LG)
# 53 lista de generos + 4 paginas
h='';y=128
for i in range(4):
    h+=tx(752,y,304,36,28,'archivo-black',Y[i][3],Y[i][0]+' ano',al='l');y+=36
    for t in G[i]:h+=tx(752,y,304,27,24,'poppins','#111',t,al='l',wt=600);y+=27
    y+=2
A['53']=('#fffaf0',tx(24,16,1032,96,76,'archivo-black','#111','<span style="color:#e8341c">32 gêneros</span> textuais para ler e escrever')+''.join(H(n,x,yy,350) for n,x,yy in [('6-21',22,126),('7-63',386,126),('8-91',22,636),('9-35',386,636)])+h+ft('#e8341c','#fff','#fff','#e8341c','archivo-black'),LG)
# 54 checklist
L=[('32','textos para ler'),('64','páginas de interpretação'),('64','páginas de gramática'),('32','folhas de ortografia'),('64','páginas de produção de texto'),('32','jogos e atividades orais'),('32','mapas mentais'),('32','provas prontas'),('32','atividades adaptadas')]
A['54']=('#f4f1ff',tx(36,20,1008,80,62,'bricolage-grotesque','#22124f','Seu ano de Português, item por item',al='l')+''.join(d(36,112+j*56,1008,50,'background:#fff;border-radius:10px')+d(50,120+j*56,34,34,'background:#22b573;border-radius:8px')+f'<svg style="position:absolute;left:55px;top:{126+j*56}px" width="24" height="22"><path d="M3 11l6 7L21 3" stroke="#fff" stroke-width="4" fill="none"/></svg>'+tx(100,112+j*56,90,50,38,'bricolage-grotesque','#6b3df0',a,al='l')+tx(190,112+j*56,820,50,31,'poppins','#22124f',b,al='l',wt=600) for j,(a,b) in enumerate(L))+''.join(H(n,x,652,328) for n,x in [('6-30',24),('7-17',376),('9-108',728)])+ft('#22124f','#fff','#22b573','#fff','bricolage-grotesque'),LG)
# 55 redação
A['55']=('#fbe3d0',tx(36,16,1008,124,68,'abril-fatface','#5a1a0a','O aluno planeja, escreve<br>e revisa em 32 gêneros','line-height:1.04')+H('9-111',28,152,502)+H('9-112',550,152,502)+chip(130,876,300,'1. Planeja','#c8402f','#fff',30,56)+chip(620,876,362,'2. Escreve e 3. Revisa','#c8402f','#fff',29,56)+tx(36,944,260,190,190,'abril-fatface','#c8402f','64')+tx(310,950,730,180,42,'poppins','#5a1a0a','páginas de produção de texto, com tabela de revisão valendo 10 pontos',al='l',wt=700,ex='line-height:1.2')+ft('#5a1a0a','#fff','#ffb488','#5a1a0a','abril-fatface'),LG)
# 56 jogos
A['56']=('#5b2eff',tx(36,16,1008,112,74,'lilita-one','#fff','Português também se aprende jogando','')+''.join(H(n,x,146,332) for n,x in [('7-113',22),('8-71',374),('9-57',726)])+tx(24,654,1032,72,58,'lilita-one','#ffd21f','32 jogos e atividades orais')+''.join(chip(24+(k%3)*347,740+(k//3)*80,338,t,'#fff','#3b16c4',26,70,r=16) for k,t in enumerate(['Memória das figuras','Trilha da crase','Caça-palavras','Dominó do sujeito','Quebra-palavras','Fato ou boato?','Dado do suspense','Entrevista maluca','Tribunal do futuro','Sarau da turma','Peleja relâmpago','Dominó dos falares','Fábrica de legendas','Quem sou eu?','Trilha dos conectivos']))+ft('#ffd21f','#2a0f8f','#2a0f8f','#fff','lilita-one'),LG)
# 57 adaptadas
A['57']=('#c9f0dd',tx(36,20,1008,126,58,'baloo-2','#0b4a35','Uma atividade adaptada em cada uma das 32 unidades','line-height:1.02')+H('7-74',28,152,502)+H('9-60',550,152,502)+''.join(chip(28+(k%2)*522,882+(k//2)*82,502,t,'#fff','#0b4a35',30,72) for k,t in enumerate(['Texto curto e direto','Figuras grandes','Marcar, ligar e completar','Mesmo tema da turma']))+tx(36,1050,1008,88,38,'poppins','#0b4a35','32 folhas de inclusão, 8 para cada ano',wt=700)+ft('#0b4a35','#fff','#ffd21f','#111','chewy'),LG)
# 58 gabarito
A['58']=('#2b2350',H('8-120',400,28,652)+tx(400,964,652,170,40,'poppins','#fff','A professora confere rápido. O aluno não vê o código na folha.' if 0 else 'As folhas do aluno vão sem código. Tudo fica no gabarito.',wt=700,ex='line-height:1.25')+tx(28,20,350,230,205,'anton','#ff9ac0','44')+tx(28,250,350,240,54,'anton','#fff','PÁGINAS DE GABARITO COMENTADO','line-height:1.15')+''.join(d(28,520+k*122,350,110,'background:#ff9ac0;border-radius:16px')+tx(40,520+k*122,326,110,30,'poppins','#2b2350',t,wt=700) for k,t in enumerate(['Respostas de cada atividade','Códigos da BNCC por folha','Resumo das habilidades','11 páginas por ano','Editável no PowerPoint']))+ft('#ff9ac0','#2b2350','#2b2350','#fff','anton'),LG)
# 59 interpretação
A['59']=('#ffe8a3',tx(36,16,1008,120,74,'chango' if 0 else 'archivo-black','#7a3b00','Primeiro o texto. Depois, 3 níveis de perguntas.','line-height:1.04')+H('6-7',28,150,502)+H('6-8',550,150,502)+''.join(d(28+k*345,876,334,164,f'background:{b};border-radius:18px')+tx(36+k*345,884,318,56,40,'archivo-black','#fff',f'Nível {k+1}')+tx(40+k*345,940,310,92,28,'poppins','#fff',t,wt=600) for k,(b,t) in enumerate([('#2f9e5b','acha a resposta no texto'),('#e08a00','junta as pistas'),('#d1361f','dá a sua opinião')]))+tx(36,1052,1008,84,38,'poppins','#7a3b00','32 textos e 64 páginas de interpretação',wt=700)+ft('#7a3b00','#fff','#ffd21f','#111','archivo-black'),LG)
# 60 sapo + prova
if not os.path.exists('sapo_c.jpg'):
    from PIL import Image
    m=Image.open('x_sapo.jpg').convert('RGB');W,Hh=m.size;m.crop((int(W*.12),int(Hh*.05),int(W*.88),int(Hh*.90))).save('sapo_c.jpg',quality=94)
A['60']=('#d9a80f',tx(36,16,1008,130,66,'gasoek-one','#0d3b36','Engolir sapo, tudo bem. Montar prova no domingo, não.','line-height:1.05')+im('sapo_c.jpg',28,158,502,710,0,'border-radius:20px;',fit='cover')+H('9-59',550,158,502)+''.join(d(28+k*258,888,250,250,'background:#0d3b36;border-radius:20px')+tx(34+k*258,896,238,130,110,'gasoek-one','#ffcf33',a)+tx(38+k*258,1024,230,104,30,'poppins','#fff',b,wt=700,ex='line-height:1.1') for k,(a,b) in enumerate([('32','provas prontas'),('32','gêneros textuais'),('64','páginas de gramática'),('532','páginas no total')]))+ft('#0d3b36','#fff','#ffcf33','#0d3b36','gasoek-one'),LG)
if __name__=='__main__':run(A,'PV',sys.argv[1:])
