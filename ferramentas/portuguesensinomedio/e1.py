from base import *
AB='archivo-black';PO='poppins'
# 01 tabela 2ª série
h=tx(40,26,1000,84,62,AB,'#fff','A 2ª série inteira, resolvida','white-space:nowrap')
h+=tx(110,116,430,36,23,PO,'#8FF5E3','LITERATURA',al='l')+tx(560,116,460,36,23,PO,'#8FF5E3','GRAMÁTICA',al='l')
for i,(a,b,c) in enumerate(T[2]):
    y=156+i*58;h+=d(36,y,1008,55,'background:%s'%('#fff' if i%2 else '#E2FBF6'))+tx(44,y,56,55,30,AB,'#0E9C86',str(i+1))+tx(110,y,440,55,29,PO,'#0B2B2A',a,al='l',wt=700)+tx(560,y,476,55,26,PO,'#0B6E60',b,al='l',wt=600)
h+=pg(2,51,36,650,330)+pg(2,61,375,650,330)+pg(2,64,714,650,330)
h+=tx(36,1120,1008,58,30,AB,'#FFD84A','173 páginas só da 2ª série')
add(1,'#07423C',h,foot('#042B27','#fff','#FFD84A','#042B27'))
# 02 sumário de livro com miniaturas, 1ª série
h=d(0,0,1080,1350,'background:#F6F0DF')+tx(60,30,640,50,28,'libre-baskerville','#8A6D3B','CADERNO DA 1ª SÉRIE',al='l')+tx(60,76,960,104,86,'dm-serif-display','#21361A','Sumário do ano',al='l')
h+=d(60,190,960,3,'background:#21361A')
for i,(a,b,c) in enumerate(T[1]):
    y=206+i*118;h+=art(1,OP[1][i],60,y+6,190,106,'border-radius:6px;')+tx(268,y+4,520,58,38,'dm-serif-display','#21361A',f'{i+1}. {a}',al='l',v='b')+tx(268,y+62,560,44,25,PO,'#5E6B45',f'{b} · {c}',al='l',wt=500)+tx(880,y+20,140,70,40,'dm-serif-display','#6A8F2F',str(7+i*20),al='r')
    if i<7:h+=d(268,y+114,752,1,'background:#C9BE9C')
add(2,'#F6F0DF',h,foot('#21361A','#fff','#CDEB9A','#21361A','dm-serif-display',sub='1ª, 2ª e 3ª série · 519 páginas · BNCC',fs=46))
# 03 painel de partidas 3ª série
h=d(0,0,1080,1350,'background:#15171B')+tx(40,28,700,70,54,'bebas-neue','#FFD23F','PORTUGUÊS · 3ª SÉRIE',al='l')+tx(700,28,340,70,38,'bebas-neue','#fff','8 UNIDADES',al='r')
h+=tx(44,104,120,34,24,'space-grotesk','#8C929B','UNID.',al='l')+tx(150,104,400,34,24,'space-grotesk','#8C929B','LITERATURA',al='l')+tx(590,104,300,34,24,'space-grotesk','#8C929B','GRAMÁTICA',al='l')
for i,(a,b,c) in enumerate(T[3]):
    y=144+i*70;h+=d(36,y,1008,64,'background:#23262C;border-radius:6px')+tx(50,y,70,64,38,'space-grotesk','#FFD23F',f'0{i+1}',al='l')+tx(150,y,430,64,32,'space-grotesk','#fff',a.upper(),'letter-spacing:.5px;',al='l')+tx(590,y,446,64,27,'space-grotesk','#FFD23F',b.upper(),al='l')
h+=pg(3,91,36,726,310)+pg(3,122,385,726,310)+pg(3,153,734,726,310)
add(3,'#15171B',h,foot('#FFD23F','#15171B','#15171B','#FFD23F','archivo-black',2))
# 04 escada da gramática
G=[('1ª série','#C9F08A','#26420E',360,['Variação linguística','Funções da linguagem','Figuras de linguagem','Acentuação','Pontuação','Ambiguidade','Formação de palavras','Coesão']),('2ª série','#5FE0CC','#06403A',230,['Substantivo e adjetivo','Pronomes','Tempos e modos','Vozes do verbo','Conjunção','Sujeito e predicado','Complementos','Aposto e vocativo']),('3ª série','#FFD84A','#4A3500',100,['Orações coordenadas','Subordinadas substantivas','Subordinadas adjetivas','Subordinadas adverbiais','Concordância','Regência e crase','Colocação pronominal','Paralelismo'])]
h=tx(40,30,640,140,62,AB,'#fff','Toda a gramática do Ensino Médio',al='l',v='t')+tx(40,186,330,140,140,AB,'#FFD84A','519',al='l')+tx(40,318,300,40,34,PO,'#fff','páginas',al='l')
for i,(n,bg,fg,y,l) in enumerate(G):
    x=36+i*340;yy=y+(i==0)*10
    h+=d(x,yy,328,1186-yy,f'background:{bg};border-radius:14px 14px 0 0')+tx(x+20,yy+12,290,56,42,AB,fg,n,al='l')+tx(x+20,yy+66,290,36,24,PO,fg,'173 páginas',al='l',wt=600)
    for j,t in enumerate(l):h+=tx(x+20,yy+112+j*48,300,44,23,PO,fg,'• '+t,'white-space:nowrap;',al='l',wt=600)
h=h.replace('left:40px;top:30px;width:640px','left:40px;top:30px;width:660px')
h+=pg(1,56,86,890,228)+pg(2,56,412,740,262)+pg(3,116,745,615,274)
add(4,'#1C1440',h,foot('#fff','#1C1440','#1C1440','#fff'))
# 05 linha do tempo
h=d(0,0,1080,1350,'background:#101B33')+tx(40,24,1000,120,60,'dm-serif-display','#fff','Do Trovadorismo ao slam,<br><b style="color:#FFD84A">24 unidades prontas</b>')
cols=[(1,'#C9F08A'),(2,'#5FE0CC'),(3,'#FFD84A')]
for c,(s,k) in enumerate(cols):
    x=36+c*340;h+=chip(x,160,328,f'{s}ª SÉRIE',k,'#101B33',28,52,AB)
    h+=d(x+52,222,4,948,f'background:{k};opacity:.5')
    for i,(a,b,_) in enumerate(T[s]):
        y=222+i*120;h+=art(s,OP[s][i],x,y+4,108,108,f'border-radius:54px;border:4px solid {k};box-sizing:border-box;')+tx(x+118,y+4,212,108,27,PO,'#fff',a,al='l',wt=700)
add(5,'#101B33',h,foot('#fff','#101B33','#101B33','#FFD84A','archivo-black',2,sub='24 unidades · 519 páginas · BNCC'))
# 06 placa
h=d(0,0,1080,1350,'background:linear-gradient(#7EC3EE,#CBE9F8 62%)')+d(0,1010,1080,180,'background:#4A4A4E')+d(0,1000,1080,12,'background:#fff')
h+=d(196,700,66,310,'background:#8D9197')+d(818,700,66,310,'background:#8D9197')
h+=d(60,40,960,690,'background:#006B3C;border:12px solid #fff;border-radius:44px;box-shadow:0 14px 30px rgba(0,0,0,.25)')
h+=tx(110,84,860,126,108,'anton','#fff','PORTUGUÊS')+tx(110,206,860,90,78,'anton','#FFD23F','ENSINO MÉDIO')+d(120,316,840,5,'background:#fff')
for i,(s,ar) in enumerate(((1,'↑'),(2,'→'),(3,'↑'))):
    y=342+i*118
    g='<svg width=70 height=70 viewBox="0 0 70 70" style="transform:rotate(%ddeg)"><path d="M35 4L64 36H47V66H23V36H6Z" fill="#fff"/></svg>'%(0 if i!=1 else 90)
    h+=d(122,y+14,70,70,'',g)+tx(216,y,440,98,46,AB,'#fff',f'{s}ª SÉRIE',al='l')+tx(560,y,400,98,42,PO,'#fff','173 páginas',al='r',wt=500)
h+=pg(1,51,240,770,280,-3)+pg(2,61,400+130,752,280,2,z=2)+tx(0,0,0,0,10,PO,'#fff','')
h=h.replace(tx(0,0,0,0,10,PO,'#fff',''),'')
h+=card(60,840,170,120,'#fff',14,'z-index:4;border:6px solid #006B3C;')+tx(70,846,150,60,50,AB,'#006B3C','519','z-index:5;')+tx(70,900,150,44,25,PO,'#006B3C','páginas','z-index:5;')
h+=card(850,840,170,120,'#fff',14,'z-index:4;border:6px solid #006B3C;')+tx(860,846,150,60,50,AB,'#006B3C','24','z-index:5;')+tx(860,900,150,44,25,PO,'#006B3C','unidades','z-index:5;')
add(6,'#CBE9F8',h,foot('#1E1F22','#fff','#FFD23F','#1E1F22'))
# 07 notas / checklist
L=[('24','unidades de 20 páginas'),('192','cartões de estudo'),('24','jogos e desafios'),('24','mapas mentais'),('24','provas prontas'),('24','atividades adaptadas'),('3','diagnósticas e 3 simulados'),('40','semanas planejadas por série')]
h=d(0,0,1080,1350,'background:#FBFAF6')+tx(40,24,400,46,32,PO,'#C98A00','‹ Notas',al='l',wt=500)+tx(56,76,960,84,60,AB,'#161616','Português do ano inteiro',al='l')+tx(56,156,900,44,31,PO,'#777','1ª, 2ª e 3ª série do Ensino Médio',al='l',wt=500)
for i,(n,t) in enumerate(L):
    y=214+i*62;h+=d(56,y+7,46,46,'background:#E3A008;border-radius:50%','<svg width=46 height=46 viewBox="0 0 46 46"><path d="M12 24l8 8 14-17" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')+tx(120,y,110,60,38,AB,'#161616',n,al='l')+tx(232,y,760,60,33,PO,'#262626',t,al='l',wt=500)
h+=pg(2,63,40,728,320)+pg(1,42,380,728,320)+pg(3,64,720,728,320)
add(7,'#FBFAF6',h,foot('#161616','#fff','#FFC93C','#161616'))
# 08 carta
ls=['Prof.,','','sua turma não vai abrir Dom Casmurro','porque você mandou.','','Mas talvez abra para defender Capitu','num tribunal, com acusação, defesa,','juiz e júri.','','A página do julgamento já está pronta.','As outras 518 também.']
h=d(0,0,1080,1350,'background:repeating-linear-gradient(#FBF7EA 0 70px,#BFD3E6 70px 72px)')+d(108,0,3,1350,'background:#E58A8A')
for i,t in enumerate(ls):
    if t:h+=tx(136,36+i*72,900,72,54,'caveat','#1D3B8B',t,al='l',v='b',ex='white-space:nowrap;')
h+=pg(2,61,640,772,330,6,z=2)+tx(136,900,460,70,48,'caveat','#555','Atividades Anos Iniciais',al='l')
add(8,'#FBF7EA',h,foot('#1D2B5C','#fff','#FFD84A','#1D2B5C'))
# 09 40 semanas
h=tx(44,30,560,250,250,'anton','#FF5A36','40',al='l')+tx(330,50,710,110,64,AB,'#1B1B1B','semanas de aula já planejadas',al='l')+tx(330,176,700,90,31,PO,'#444','Literatura, gramática, escrita, projeto e jogo de cada unidade',al='l',wt=500)
h+=d(0,300,1080,890,'background:#FF5A36')+pg(3,3,220,326,600,0,z=3)+pg(2,3,30,430,480,-6,z=1)+pg(1,3,570,430,480,6,z=1)
add(9,'#FFF4EC',h,foot('#1B1B1B','#fff','#FF5A36','#fff',k=3))
# 10 bento
def cell(x,y,w,hh,bg,fg,n,t,ns=100):return card(x,y,w,hh,bg,26)+tx(x+24,y+12,w-48,ns+10,ns,AB,fg,n,al='l')+tx(x+24,y+ns+22,w-48,70,27,PO,fg,t,al='l',v='t',wt=600)
h=tx(36,20,1008,72,52,AB,'#1a1a1a','O que vem para a sua aula',al='l')
h+=card(36,104,664,380,'#1F1147',26)+tx(64,120,420,190,176,AB,'#FFD84A','519',al='l')+tx(64,320,380,120,36,PO,'#fff','páginas para o aluno, em 3 cadernos',al='l',v='t',wt=600)+win(P(2,51),440,136,230,320,230,ex='border-radius:8px;')
h+=cell(716,104,328,182,'#C9F08A','#26420E','24','unidades completas',84)+cell(716,302,328,182,'#5FE0CC','#06403A','111','exemplos resolvidos',84)
h+=card(36,500,328,330,'#FFD84A',26)+tx(60,510,280,110,100,AB,'#4A3500','192',al='l')+tx(60,618,280,70,28,PO,'#4A3500','cartões de estudo',al='l',v='t',wt=600)+win(P(2,63),60,672,280,140,470,30,125,'border-radius:8px;')
h+=card(380,500,328,330,'#FF7B5C',26)+tx(404,510,280,110,100,AB,'#fff','24',al='l')+tx(404,618,280,50,28,PO,'#fff','jogos diferentes',al='l',v='t',wt=600)+win(P(3,122),404,672,280,140,300,10,205,'border-radius:8px;')
h+=card(724,500,320,330,'#E8DCFF',26)+tx(748,510,280,110,100,AB,'#3A1D8C','24',al='l')+tx(748,618,280,50,28,PO,'#3A1D8C','mapas mentais',al='l',v='t',wt=600)+win(P(2,64),748,672,272,140,290,8,55,'border-radius:8px;')
h+=cell(36,846,328,166,'#fff','#1a1a1a','24','provas prontas',76)+cell(380,846,328,166,'#fff','#1a1a1a','24','adaptadas',76)+cell(724,846,320,166,'#fff','#1a1a1a','40','semanas por série',76)
h+=card(36,1028,1008,140,'#0E7C6B',26)+tx(64,1028,952,140,40,AB,'#fff','E o gabarito comentado, com o código da BNCC em cada página')
add(10,'#EFEDE6',h,foot('#1F1147','#fff','#FFD84A','#1F1147'))
# 11 Tribunal de Capitu
h=d(0,0,1080,1350,'background:radial-gradient(circle at 60% 40%,#7A1F26,#2A0A0E)')+tx(40,30,1000,130,112,'abril-fatface','#fff','Capitu no banco dos réus')+tx(90,160,900,92,34,PO,'#FFD9C9','Júri simulado de Dom Casmurro: a turma lê, argumenta e dá o veredito',wt=500)
h+=pg(2,61,390,270,644,0,z=2)
for i,(a,b) in enumerate((('4 alunos','acusam'),('4 alunos','defendem'),('1 juiz','comanda o tempo'),('O júri','decide'))):
    h+=card(40,280+i*224,320,200,'#F6E6D3',18)+tx(56,296+i*224,288,96,56,'abril-fatface','#7A1F26',a)+tx(56,392+i*224,288,64,34,PO,'#2A0A0E',b,wt=600)
add(11,'#3A1212',h,foot('#1E0808','#fff','#5FE0CC','#0B2B2A','dm-serif-display',fs=46,sub='519 páginas · 24 unidades · BNCC'))
# 12 cartões
h=tx(40,20,560,220,230,AB,'#0A3D36','192',al='l')+tx(600,48,450,170,52,AB,'#0A3D36','cartões de estudo prontos',al='l')
h+=pg(2,63,40,262,600,-2,z=1)
def fold(x,y,w,q,r,rot):return d(x,y,w,150,f'background:#fff;border:3px dashed #0A3D36;box-sizing:border-box;border-radius:6px;transform:rotate({rot}deg);z-index:4;box-shadow:0 12px 24px rgba(0,0,0,.28)',tx(14,6,w-34,132,30,PO,'#0A3D36',q,wt=700))
h+=fold(680,280,360,'O que é ironia?','',3)+fold(690,452,350,'O que é um apólogo?','',-3)+fold(676,626,364,'Para que serve o subjuntivo?','',2)
for i,t in enumerate(('Recorta','Dobra','Responde sem espiar','Repete')):
    h+=d(676,816+i*76,58,58,'background:#0A3D36;border-radius:50%')+tx(676,816+i*76,58,58,30,AB,'#8FF5E3',str(i+1))+tx(750,816+i*76,300,58,30,PO,'#0A3D36',t,al='l',wt=700)
add(12,'#8FF5E3',h,foot('#0A3D36','#fff','#FFD84A','#0A3D36'))
# 13 um cartão gigante
h=tx(40,34,1000,60,36,PO,'#fff','Responda sem espiar:',wt=600)
h+=d(70,120,940,430,'background:#fff;border-radius:18px;transform:rotate(-2deg);box-shadow:0 24px 50px rgba(0,0,0,.35)',tx(50,30,840,370,86,'dm-serif-display','#2B1470','O que é um narrador não confiável?'))
h+=d(70,580,940,250,'background:#FFD84A;border-radius:18px;transform:rotate(1.5deg);box-shadow:0 24px 50px rgba(0,0,0,.35)',tx(40,14,860,46,26,AB,'#7A5B00','VERSO DO CARTÃO')+tx(40,60,860,170,42,PO,'#2B1470','Quem conta tem interesse na história, e a versão pode ser falsa.',wt=700))
h+=tx(50,870,420,130,130,AB,'#FFD84A','192',al='l')+tx(50,1000,520,130,36,PO,'#fff','cartões como este, 8 em cada unidade, para o aluno estudar sozinho',al='l',v='t',wt=500)
h+=win(P(2,63,1),610,860,430,330,620,40,150,'border-radius:12px 12px 0 0;box-shadow:0 0 30px rgba(0,0,0,.4);')
add(13,'#4C2BC2',h,foot('#fff','#2B1470','#4C2BC2','#fff'))
# 14 Detetive
h=art(2,6456,0,0,1080,1190,'filter:brightness(.38) sepia(.4);')+tx(40,36,1000,130,104,'special-elite','#fff','5h da manhã.<br>Sumiu a lata de moedas.'.split('<br>')[0],al='l')+tx(40,150,1000,80,58,'special-elite','#FFD84A','A lata de moedas sumiu.',al='l')
h+=pg(2,82,300,262,640,2.5,z=2)
for i,(n,a) in enumerate((('ROSA','lavadeira'),('TITO','padeiro'),('ZECA','vigia'))):
    h+=d(36,300+i*190,230,160,'background:#F3E9D2;transform:rotate(%ddeg);box-shadow:0 10px 20px rgba(0,0,0,.5);z-index:3'%(-4+i*3),tx(10,14,210,80,54,'special-elite','#8B1A1A',n)+tx(10,96,210,44,28,'special-elite','#333',a))
h+=tx(36,890,240,190,33,'special-elite','#fff','O Cortiço vira um caso para a turma resolver',al='l',v='t')
add(14,'#1d1510',h,foot('#F3E9D2','#2a1a10','#8B1A1A','#fff',sub='24 jogos em 519 páginas · gabarito com BNCC'))
# 15 sudoku
h=tx(40,26,640,170,76,AB,'#3B2C00','Sudoku.<br>De crase.',al='l',v='t')+tx(40,214,560,80,31,PO,'#3B2C00','A regra entra jogando, e a turma pede outra rodada.'.replace(', e a turma pede outra rodada',''),al='l',wt=600)
h+=tx(720,10,320,290,300,'dm-serif-display','#fff','à')
h+=win(P(3,122,1),40,300,1000,890,1000,0,60,'border-radius:20px 20px 0 0;'+SHD)
add(15,'#FFC928',h,foot('#3B2C00','#fff','#FFC928','#3B2C00',sub='24 jogos em 519 páginas · gabarito com BNCC'))
# 16 batalha naval
h=d(0,0,1080,1350,'background:radial-gradient(circle at 50% 60%,#0E5C8A,#06263F)')
for r in (180,320,460,600):h+=d(540-r,700-r,2*r,2*r,'border:2px solid rgba(120,230,255,.25);border-radius:50%;box-sizing:border-box')
h+=tx(40,28,1000,100,82,'bebas-neue','#8DF0FF','B-2: “OBEDECER”. FOGO!'.replace('“OBEDECER”','OBEDECER'))+tx(100,128,880,80,33,PO,'#fff','Batalha naval de verbos: para acertar, o aluno precisa do complemento certo',wt=500)
h+=pg(2,142,215,226,650,0,z=2)
add(16,'#06263F',h,foot('#8DF0FF','#06263F','#06263F','#fff',sub='24 jogos em 519 páginas · gabarito com BNCC'))
# 17 fuga
h=d(0,0,1080,1350,'background:repeating-linear-gradient(90deg,#3B2712 0 118px,#2A1B0B 118px 124px)')+tx(40,30,1000,110,100,'abril-fatface','#FFD84A','Fuga da Sala 1915')+tx(100,146,880,84,33,PO,'#fff','A turma ficou presa na repartição de Policarpo. Só sai quem resolver os 4 enigmas.',wt=500)
h+=pg(3,22,330,256,630,2,z=2)
for i,n in enumerate('????'):h+=card(60,330+i*170,190,146,'#1c1408',20,'border:5px solid #C99A2E;box-shadow:inset 0 0 26px #000')+tx(60,330+i*170,190,146,96,'anton','#FFD84A',n)
add(17,'#1c1408',h,foot('#1c1408','#fff','#FFD84A','#1c1408',sub='24 jogos em 519 páginas · gabarito com BNCC'))
# 18 24 jogos
J=[['Quem Disse Isso?','Caça ao Trovador','O Tribunal das Barcas','Quebra-Cabeça do Soneto','Trilha do Rio das Garças','Labirinto das Antíteses','Código dos Inconfidentes','Bingo da Internet'],['Dominó Romântico','Quem Sou Eu?','O Cofre do Bruxo','Detetive do Cortiço','Oficina de Rimas','Caça-Sinestesias','Batalha Naval de Verbos','Trilha da Liberdade'],['Fuga da Sala 1915','Quebra-Cabeça de 22','Memória Modernista','Quem Escreveu?','Caminho da Seca','Sudoku de Crase','Mapa das Vozes','Trilha do Enem']]
h=tx(36,20,300,200,210,AB,'#fff','24',al='l')+tx(346,40,700,160,58,AB,'#fff','jogos para a aula de Português',al='l')
for c,(k,fg) in enumerate((('#C9F08A','#26420E'),('#5FE0CC','#06403A'),('#FFD84A','#4A3500'))):
    x=36+c*340;h+=card(x,226,328,470,k,20)+tx(x+18,234,292,46,30,AB,fg,f'{c+1}ª série',al='l')
    for j,t in enumerate(J[c]):h+=tx(x+18,284+j*50,298,48,25,PO,fg,t,'white-space:nowrap;',al='l',wt=600)
h+=pg(1,102 if 0 else 42,30,716,330,-2)+pg(2,162,375,712,330,0,z=2)+pg(3,102,722,716,330,2)
add(18,'#C2185B',h,foot('#fff','#7A0D38','#C2185B','#fff'))
# 19 mapa mental
h=tx(40,24,1000,90,66,AB,'#0B2B2A','O Realismo inteiro em 1 página')+tx(90,112,900,50,33,PO,'#0B2B2A','24 mapas mentais, um por unidade',wt=600)
h+=pg(2,64,195,180,690,0,z=3)+pg(1,44,-40,330,420,-7,z=1)+pg(3,44,700,330,420,7,z=1)
add(19,'#FFB199',h,foot('#0B2B2A','#fff','#FFB199','#0B2B2A'))
# 20 prova + gabarito
h=tx(40,26,1000,150,66,AB,'#fff','A prova está pronta.<br><b style="color:#8FF5E3">A correção também.</b>')
h+=pg(2,65,30,200,620,-1.5,z=1)+pg(2,181,520,330,535,3,z=2)
h+=chip(60,1092,470,'24 provas de 10 pontos','#FFD84A','#0F1F4B',30,64,AB,ex='z-index:4;')
add(20,'#1E3A9E',h,foot('#0F1F4B','#fff','#8FF5E3','#0F1F4B'))
if __name__=='__main__':run(A,'EM',sys.argv[1:])
