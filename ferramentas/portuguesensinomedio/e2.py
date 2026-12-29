from base import *
AB='archivo-black';PO='poppins'
# 21 gabarito
h=tx(40,26,1000,150,64,AB,'#0F3B2E','As respostas já vêm comentadas',al='l',v='t')
h+=pg(1,175,440,196,625,2,z=2)
for i,(n,t) in enumerate((('77','páginas de gabarito, fora das 519'),('54','habilidades de Português da BNCC no conjunto'),('BNCC','código de cada página do aluno'))):
    y=210+i*320;h+=tx(40,y,420,130,120 if i<2 else 92,AB,'#E4572E',n,al='l')+tx(40,y+132,380,130,33,PO,'#0F3B2E',t,al='l',v='t',wt=600)
add(21,'#DDF3C9',h,foot('#0F3B2E','#fff','#E4572E','#fff'))
# 22 exemplo resolvido
h=tx(40,24,1000,60,38,PO,'#0B2B2A','“Marcela amou-me durante quinze meses e onze contos de réis.”','white-space:nowrap;',wt=600)+tx(40,90,1000,130,100,'dm-serif-display','#0B2B2A','Onde está a ironia?')
h+=win(P(2,50,1),40,240,1000,312,1150,75,502,'border-radius:18px;')
h+=tx(40,600,470,190,190,AB,'#0B2B2A','111',al='l')+tx(40,790,440,180,38,PO,'#0B2B2A','exemplos resolvidos passo a passo, antes do exercício',al='l',v='t',wt=600)
h+=pg(2,50,520,600,470,2,z=1)
add(22,'#5FE0CC',h,foot('#0B2B2A','#fff','#FFD84A','#0B2B2A'))
# 23 unidade por dentro
h=tx(40,22,1000,80,58,AB,'#fff','1 unidade = 20 páginas prontas','white-space:nowrap')+tx(40,100,1000,46,30,PO,'#FFD84A','Veja a do Machado de Assis inteira. São 24 assim.',wt=600)
for i in range(20):h+=pg(2,47+i,46+(i%5)*200,166+(i//5)*254,178,0,'box-shadow:0 6px 14px rgba(0,0,0,.35);')
add(23,'#0B5D54',h,foot('#fff','#0B3B36','#0B5D54','#fff'))
# 24 oficina
h=tx(40,24,1000,150,64,AB,'#1B1B1B','Da ideia ao texto final,<br>com grade de correção')
h+=pg(3,59,24,200,506,-2,z=1)+pg(3,60,540,220,506,2,z=2)
G=['crônica','soneto','resenha','manifesto','paródia','editorial','carta aberta','dissertação']
for i,t in enumerate(G):h+=chip(30+(i%4)*257,1000+(i//4)*78,249,t,'#1B1B1B' if i%2 else '#7A3EF0','#fff',28,64,ex='z-index:5;')
h+=chip(330,934,420,'24 gêneros para escrever','#FFD84A','#1B1B1B',27,60,AB,ex='z-index:6;')
add(24,'#E9DDFF',h,foot('#7A3EF0','#fff','#FFD84A','#1B1B1B',k=1))
# 25 adaptada
h=d(0,0,540,1190,'background:#5FE0CC')+d(540,0,540,1190,'background:#FFD84A')+tx(40,26,1000,150,66,AB,'#12302C','Mesma aula.<br>Ninguém fica de fora.')
h+=pg(2,51,20,290,500,0,z=1)+pg(2,66,560,290,500,0,z=1)+chip(60,210,420,'Texto da turma','#12302C','#fff',31,62)+chip(600,210,420,'Versão adaptada','#12302C','#fff',31,62)
h+=tx(60,1020,960,140,46,AB,'#12302C','24 atividades adaptadas,<br>uma em cada unidade')
add(25,'#5FE0CC',h,foot('#12302C','#fff','#FFD84A','#12302C'))
# 26 redação
h=tx(40,28,1000,150,68,AB,'#fff','A redação modelo aberta, parágrafo por parágrafo')
h+=pg(3,153,390,206,660,1.5,z=1)
for i,t in enumerate(('Introdução','Argumento 1','Argumento 2','Proposta')):
    h+=card(30,360+i*190,330,130,['#FFD84A','#5FE0CC','#C9F08A','#FFB199'][i],18,'z-index:3;')+tx(46,366+i*190,298,64,40,AB,'#24106B',t,'z-index:4;white-space:nowrap;')+tx(46,424+i*190,298,50,27,PO,'#24106B',['tema e tese','causa e efeito','exemplo real','quem faz o quê'][i],'z-index:4;',wt=600)
add(26,'#5B2BE0',h,foot('#24106B','#fff','#FFD84A','#24106B',sub='Dissertação na 3ª série · 519 páginas'))
# 27 vidas secas
h=tx(40,24,1000,150,78,'dm-serif-display','#3B1605','A família de Vidas Secas já está a caminho da sua aula')
h+=art(3,7914,0,180,1080,560)
h+=pg(3,92,40,722,390,-2,z=2)+pg(3,102,345,730,390,0,z=3)+pg(3,104,650,722,390,2,z=2)
add(27,'#F4C27A',h,foot('#3B1605','#fff','#F4C27A','#3B1605','dm-serif-display',fs=46,sub='Unidade de Graciliano Ramos · 519 páginas'))
# 28 diabo
h=d(0,0,1080,1350,'background:radial-gradient(circle at 50% 70%,#E23A1C,#7A0C0C)')+tx(40,28,1000,150,82,'abril-fatface','#fff','O Diabo está esperando a sua turma no cais')+tx(60,182,960,50,33,PO,'#FFD84A','Auto da Barca do Inferno, de Gil Vicente',wt=600)
h+=pg(1,51,60,250,650,-2,z=2)+pg(1,50,700,420,360,3,z=1)+pg(1,62,700,840,360,-3,z=3)
add(28,'#7A0C0C',h,foot('#1A0505','#fff','#FFD84A','#1A0505','dm-serif-display',fs=46,sub='Literatura, teatro e jogo · 519 páginas'))
# 29 vozes negras
h=art(2,14459,0,0,1080,600)+d(0,600,1080,600,'background:#12372F')+tx(40,614,1000,120,60,'dm-serif-display','#fff','Maria Firmina dos Reis e Luiz Gama têm unidade inteira aqui')
for i,p in enumerate((149,150,151,162)):h+=pg(2,p,30+i*258,756,246,0,z=1)
h+=tx(40,1118,1000,60,32,PO,'#8FF5E3','Vozes negras do século XIX · 20 páginas',wt=600)
add(29,'#12372F',h,foot('#F6E6D3','#12372F','#12372F','#fff','dm-serif-display',fs=46,sub='1ª, 2ª e 3ª série · 519 páginas'))
# 30 pessoa
h=tx(40,24,1000,100,84,'dm-serif-display','#1C2A4A','Quatro poetas. Uma pessoa.')
for i,(a,n) in enumerate(((6098,'Fernando Pessoa'),(6212,'Alberto Caeiro'),(6217,'Ricardo Reis'),(6222,'Álvaro de Campos'))):
    x=36+i*256;h+=card(x,140,240,300,'#fff',18)+f'<img src="{Ar(3,a)}" style="position:absolute;left:{x+14}px;top:154px;width:212px;height:212px;border-radius:10px;object-fit:cover;object-position:50% 60%">'+tx(x+6,372,228,60,27,PO,'#1C2A4A',n,wt=700)
h+=pg(3,71,40,470,495,-1.5,z=2)+pg(3,69,550,480,490,1.5,z=2)
add(30,'#BFD7F5',h,foot('#1C2A4A','#fff','#FFD84A','#1C2A4A','dm-serif-display',fs=46,sub='Unidade 4 da 3ª série · 519 páginas'))
# 31 grupo
def bub(x,y,w,hh,who,t,bg,c):return card(x,y,w,hh,bg,20,'box-shadow:0 3px 6px rgba(0,0,0,.18);')+tx(x+22,y+10,w-44,36,25,PO,c,who,al='l',wt=700)+tx(x+22,y+44,w-44,hh-54,33,PO,'#1b1b1b',t,al='l',v='t',wt=500)
h=tx(40,20,1000,140,60,AB,'#0B3B2E','E se os narradores do Machado tivessem um grupo?')
h+=card(40,176,1000,640,'#E9E0D0',30)+card(40,176,1000,92,'#0B6E57',30)+d(40,230,1000,40,'background:#0B6E57')+tx(80,180,900,86,38,PO,'#fff','Narradores sem Filtro',al='l',wt=700)
h+=bub(64,290,660,140,'Narrador 1','Meu primo é generoso: sempre dá conselhos, nunca dinheiro.','#fff','#C2410C')+bub(400,444,616,100,'Narrador 2','Calma, leitora apressada, já chego.'.replace('já chego.','já chego ao beijo.'),'#D7F8C8','#0B6E57')+bub(64,558,640,100,'Narrador 3','Não sou ciumento. Só li o diário dela 3 vezes.'.replace('3 vezes','três vezes'),'#fff','#7A3EF0')+bub(330,672,686,130,'Narrador 4','Foi muito cumprimentado. O casaco era novo; o homem, o mesmo.','#D7F8C8','#0B6E57')
h+=pg(2,50,60,840,470,-2,z=2)+tx(560,850,480,130,46,AB,'#0B3B2E','É atividade de verdade: ironia na 2ª série',al='l',v='t')+tx(560,1030,470,130,32,PO,'#0B3B2E','24 unidades que falam a língua da turma',al='l',v='t',wt=600)
add(31,'#B8EBD6',h,foot('#0B3B2E','#fff','#FFD84A','#0B3B2E'))
# 32 quiz
h=tx(40,30,1000,50,34,PO,'#BFD7F5','De quem é este verso?',wt=600)+tx(60,90,960,230,84,'dm-serif-display','#fff','“Tudo vale a pena<br>se a alma não é pequena.”')
for i,(l,t,bg,fg) in enumerate((('A','Luís de Camões','#22365F','#fff'),('B','Fernando Pessoa','#22365F','#fff'),('C','Olavo Bilac','#22365F','#fff'))):
    y=350+i*120;h+=card(60,y,520,100,bg,20)+tx(84,y,70,100,50,AB,fg,l)+tx(170,y,400,100,38,PO,fg,t,al='l',wt=700)
h+=pg(3,71,600,350,450,2,z=2)+tx(60,760,520,150,56,AB,'#fff','A sua turma acerta?',al='l')+tx(60,930,500,230,38,PO,'#BFD7F5','São 24 unidades com texto literário, análise e interpretação em 3 níveis',al='l',v='t',wt=500)
add(32,'#0E1B36',h,foot('#FFD84A','#0E1B36','#0E1B36','#fff'))
# 33 crase
h=tx(40,40,1000,150,128,'dm-serif-display','#fff','Cheirar <b style="color:#3B0A2A">a</b> rosa.')+tx(40,190,1000,150,128,'dm-serif-display','#fff','Cheirar <b style="color:#3B0A2A">à</b> rosa.')+tx(40,350,1000,60,42,AB,'#3B0A2A','Um acento. Outro sentido.')
h+=win(P(3,117,1),60,440,960,750,960,0,0,'border-radius:14px 14px 0 0;'+SHD)
add(33,'#FF6F91',h,foot('#3B0A2A','#fff','#FF6F91','#3B0A2A',sub='Crase, regência e mais · 519 páginas'))
# 34 streaming
h=d(0,0,1080,1350,'background:#0D0F14')+art(1,4947,0,0,1080,470,'-webkit-mask-image:linear-gradient(#000 60%,transparent);')
h+=tx(40,440,1000,90,74,AB,'#fff','3 temporadas, 24 episódios',al='l')
for s in (1,2,3):
    y=536+(s-1)*214;h+=tx(40,y,600,40,30,PO,['','#C9F08A','#5FE0CC','#FFD84A'][s],f'Temporada {s} · {s}ª série',al='l',wt=700)
    for j,i in enumerate(([1,2,3,5],[1,2,4,5],[1,3,4,7])[s-1]):
        x=40+j*254;h+=art(s,OP[s][i],x,y+44,240,122,'border-radius:10px;')+tx(x,y+168,240,38,24,PO,'#fff',T[s][i][0].replace('Romantismo: prosa','Iracema').replace('Modernismo: 1ª fase','Modernismo'),'white-space:nowrap;',al='l',wt=600)
add(34,'#0D0F14',h,foot('#fff','#0D0F14','#E11D2E','#fff',k=1))
# 35 galeria
h=d(0,0,1080,1350,'background:linear-gradient(#EDE7DB,#D9D0BF 88%,#8A6B4A 88%)')+tx(40,24,1000,130,64,'dm-serif-display','#2B2118','Sua sala vira galeria da<br>Literatura em português')
for i,(s,k,t) in enumerate(((1,1,'Trovadorismo'),(1,3,'Camões'),(2,1,'Iracema'),(2,5,'Cruz e Sousa'),(3,3,'Fernando Pessoa'),(3,7,'Slam'))):
    x=50+(i%2)*505;y=176+(i//2)*330;h+=art(s,OP[s][k],x,y,475,250,'border:14px solid #7A5632;box-sizing:border-box;box-shadow:0 14px 26px rgba(0,0,0,.35);')+card(x+100,y+258,275,48,'#fff',4,'box-shadow:0 3px 6px rgba(0,0,0,.2);')+tx(x+106,y+258,263,48,24,'libre-baskerville','#2B2118',f'{t} · {s}ª série','white-space:nowrap;')
add(35,'#EDE7DB',h,foot('#2B2118','#fff','#E8C98F','#2B2118','dm-serif-display',fs=46,sub='24 unidades ilustradas · 519 páginas'))
# 36 player
h=d(0,0,1080,1350,'background:linear-gradient(#2E5A1C,#10200A)')+tx(40,24,1000,60,40,AB,'#C9F08A','Trovadorismo em playlist comentada')
h+=art(1,2410,40,104,1000,440,'border-radius:20px;')+tx(40,560,1000,70,54,PO,'#fff','Ai flores, ai flores do verde pino','white-space:nowrap;',al='l',wt=700)+tx(40,626,1000,48,33,PO,'#B9D3A6','D. Dinis · século XIII',al='l',wt=500)
h+=d(40,700,1000,8,'background:#56764A;border-radius:4px')+d(40,700,380,8,'background:#C9F08A;border-radius:4px')+d(408,690,28,28,'background:#fff;border-radius:50%')
h+=pg(1,31,40,746,320,-1.5)+pg(1,33,380,746,320,0,z=2)+pg(1,39,720,746,320,1.5)
add(36,'#10200A',h,foot('#C9F08A','#10200A','#10200A','#C9F08A',sub='Texto, gramática e podcast · 519 páginas'))
# 37 capas
h=tx(40,20,480,220,230,AB,'#fff','519',al='l')+tx(560,44,480,180,52,AB,'#FFD84A','páginas de Português para o Ensino Médio',al='l')
h+=im(P(1,1),10,320,450,None,-7,SHD)+im(P(3,1),620,320,450,None,7,SHD)+im(P(2,1,1),270,270,540,None,0,SHD+'z-index:3;')
for i,(t,c,x) in enumerate((('1ª SÉRIE','#C9F08A',36),('2ª SÉRIE','#5FE0CC',390),('3ª SÉRIE','#FFD84A',744))):h+=chip(x,1080,300,t,c,'#10243E',36,80,AB,ex='z-index:5;')
add(37,'#1B4DB1',h,foot('#10243E','#fff','#FFD84A','#10243E'))
# 38 mosaico
h=d(0,0,1080,250,'background:#FFD84A')+tx(36,14,480,220,220,AB,'#1B1B1B','519',al='l')+tx(540,30,510,190,50,AB,'#1B1B1B','páginas. Todas elas estão nesta imagem.',al='l')
h+='<img src="mos.png" style="position:absolute;left:0;top:256px;width:1080px">'
add(38,'#1B1B1B',h,foot('#1B1B1B','#fff','#FFD84A','#1B1B1B'))
# 39 jornal
LB='libre-baskerville';IK='#1a1a1a'
h=tx(40,14,1000,110,92,'unifrakturmaguntia',IK,'A Folha do Bruxo')+d(40,124,1000,3,f'background:{IK}')+tx(40,128,1000,40,23,LB,IK,'Edição da 2ª série · Literatura, gramática e escrita')+d(40,170,1000,3,f'background:{IK}')
h+=tx(40,180,1000,130,58,LB,IK,'Cortiço acorda às cinco da manhã',ex='letter-spacing:-1px;').replace('height:130px','height:84px')
h+=art(2,6456,40,268,620,340,'filter:grayscale(1) contrast(1.05);')+tx(40,612,620,64,23,LB,'#444','Capítulo III, de Aluísio Azevedo: texto, análise e exposição de fotos',al='l',wt=400)
for i,(a,b) in enumerate((('Defunto narra as próprias memórias','Realismo, unidade 3'),('Agulha e linha brigam no ateliê','Um Apólogo, texto inteiro da aula'.replace('texto inteiro da aula','para ler e analisar')),('Marido acusa Capitu sem provas','Júri simulado pronto'))):
    y=268+i*136;h+=tx(690,y,350,84,30,LB,IK,a,al='l',v='t')+tx(690,y+86,350,34,21,LB,'#555',b,al='l',wt=400)+d(690,y+126,350,1,'background:#999')
h+=d(40,690,1000,3,f'background:{IK}')
for i,p in enumerate((71,51,61)):h+=pg(2,p,40+i*345,712,310,0,'box-shadow:0 6px 14px rgba(0,0,0,.3);')
h+=tx(40,1150,1000,36,24,LB,IK,'173 páginas nesta série · 519 no material completo')
add(39,'#F1ECDF',h,foot(IK,'#fff','#fff',IK))
# 40 editável
h=tx(40,22,1000,130,60,AB,'#fff','Troque o texto, a questão, o nome da escola')
h+=card(40,170,1000,1000,'#F3F2F1',16,'box-shadow:0 24px 50px rgba(0,0,0,.4);')+d(40,170,1000,60,'background:#B7472A;border-radius:16px 16px 0 0')+tx(64,170,800,60,26,PO,'#fff','Português Ensino Médio 2ª Série EDITÁVEL.pptx',al='l',wt=600)
h+=tx(64,234,940,50,25,PO,'#444','Arquivo &nbsp; Página Inicial &nbsp; Inserir &nbsp; Design &nbsp; Revisão',al='l',wt=500)+d(40,286,1000,2,'background:#D0CECC')
for i in range(5):h+=im(P(2,59+i),60,302+i*172,115,None,0,'outline:%s;'%('4px solid #B7472A' if i==2 else '1px solid #bbb'))
h+=d(200,288,2,880,'background:#D0CECC')+win(P(2,61,1),250,304,740,866,740,0,0,'box-shadow:0 4px 14px rgba(0,0,0,.25);')
x,y,w,hh=345,384,550,62
h+=d(x,y,w,hh,'border:3px solid #2B7CD3;box-sizing:border-box;z-index:4')
for a in (0,.5,1):
    for b in (0,1):h+=d(x+a*w-8,y+b*hh-8,16,16,'background:#fff;border:3px solid #2B7CD3;border-radius:50%;box-sizing:border-box;z-index:5')
h+=chip(700,1060,320,'100% editável','#FFD84A','#4A1608',30,70,AB,ex='z-index:6;')
add(40,'#D9532C',h,foot('#4A1608','#fff','#FFD84A','#4A1608',sub='519 páginas em PDF e PowerPoint · BNCC'))
if __name__=='__main__':run(A,'EM',sys.argv[1:])
