from base import *
import sys
# 21 elevador
h=d(0,0,1080,1170,'background:linear-gradient(90deg,#8e99a8,#c9d1db 30%,#e6ebf0 50%,#c9d1db 70%,#8e99a8)')+tx(24,18,1032,180,80,'krona-one','#1b2430','Qual andar, professora?','line-height:1.1')+d(40,212,520,936,'background:#1b2430;border-radius:26px;box-shadow:inset 0 0 0 6px #5a6675')
for k,i in enumerate([4,3,2,1,0]):
    y=232+k*182;on=i==2
    h+=d(66,y+8,150,150,f'background:{C[i]};border-radius:50%;box-shadow:0 0 {40 if on else 0}px {C[i]},inset 0 0 0 8px rgba(255,255,255,.75)')+tx(66,y+8,150,150,70,'krona-one','#fff',O[i])+tx(232,y+4,310,60,42,'poppins','#fff',f'{PG[i]} páginas',al='l',wt=700)+tx(232,y+64,316,100,27,'poppins','#c7d3e0',', '.join([T[i][q] for q in (1,2,5)]),al='l',wt=500,ex='line-height:1.25')
h+=S('3-30',596,212,446,2)+chip(620,850,400,'3º ano: multiplicação',C[2],'#fff',31,60)+tx(590,924,460,226,44,'poppins','#1b2430','Vai dar aula de 1º ao 5º ano? O material sobe com você.',wt=700,ex='line-height:1.2')
A['21']=('#c9d1db',h+ft('#1b2430','#fff','#ffd21f','#111','krona-one'),LG)
# 22 cartão de embarque
h=tx(24,20,1032,170,74,'archivo-black','#fff','Embarque imediato: vai dar aula de 1º ao 5º ano','line-height:1.08')
h+=d(30,214,1020,560,'background:#fff;border-radius:34px;box-shadow:0 18px 34px rgba(0,0,0,.35)')+d(30,214,1020,96,'background:#ff6b2c;border-radius:34px 34px 0 0')+tx(64,220,640,84,42,'archivo-black','#fff','CARTÃO DA PROFESSORA',al='l')+tx(700,220,316,84,34,'jetbrains-mono','#fff','PORTÃO 1 A 5',al='r')
h+=tx(64,326,300,40,27,'jetbrains-mono','#777','DE',al='l')+tx(64,362,330,130,110,'archivo-black','#0f2a5c','1º',al='l')+tx(400,362,280,130,84,'archivo-black','#ff6b2c','→')+tx(700,326,316,40,27,'jetbrains-mono','#777','PARA',al='r')+tx(700,362,316,130,110,'archivo-black','#0f2a5c','5º ano',al='r')
h+=d(64,508,952,0,'border-top:6px dashed #c9c9c9')+''.join(tx(50+i*196,522,192,40,27,'jetbrains-mono','#777',f'{O[i]} ANO')+tx(50+i*196,560,192,76,64,'archivo-black',C[i],str(PG[i]))+tx(50+i*196,632,192,38,27,'poppins','#333','páginas',wt=600) for i in range(5))+tx(64,684,952,74,34,'poppins','#0f2a5c','Bagagem: 6 matérias, códigos BNCC e 20 bônus',wt=700)
h+=five(806,['19','27','32','45','32'],200,x0=18,lab=False)+chip(150,1096,780,'Do 1º ao 5º ano, tudo 100% editável','#ffd21f','#111',33,62)
A['22']=('#0f2a5c',h+ft('#ff6b2c','#fff','#fff','#0f2a5c','archivo-black'),LG)
# 23 só 1º ano
KM=[('Português',190),('Matemática',185),('Geografia',98),('Ciências',84),('História',67),('Ensino Religioso',53)]
h=tx(24,18,1032,100,84,'bagel-fat-one','#fff','Vai dar aula no 1º ano?')+tx(24,116,560,60,41,'bagel-fat-one','#fff2a8','Então respira e olha isso:',al='l')+tx(20,176,470,250,240,'bagel-fat-one','#fff','876')+tx(20,420,470,64,54,'bagel-fat-one','#fff2a8','páginas no kit')
h+=d(24,500,466,520,'background:#fff;border-radius:30px')+''.join(tx(50,516+i*80,300,74,36,'poppins','#7d1040',a,al='l',wt=600)+tx(340,516+i*80,126,74,52,'bagel-fat-one','#e63e7b',str(b),al='r') for i,(a,b) in enumerate(KM))
h+=S('1-35',520,190,520,3)+S('1-02',540,740,300,-5)+S('1-20',770,770,290,4)+d(0,1036,1080,134,'background:#fff2a8')+tx(24,1040,1032,126,37,'poppins','#7d1040','+ 9 bônus: silabário, fichas de palavras, jogos, alfabeto móvel, frases para recortar e mais',wt=700,ex='line-height:1.25')
A['23']=('#e63e7b',h+ft('#7d1040','#fff','#fff2a8','#111','bagel-fat-one',sub='1º ano: 876 páginas · BNCC · 100% editável'),LG)
# 24 2º x 3º
h=d(0,0,540,1170,f'background:{C[1]}')+d(540,0,540,1170,f'background:{C[2]}')+bal(30,20,1020,140,'#fff',(180,150,260,150,200,196))+tx(50,24,980,132,60,'titan-one','#111','Pegou o 2º ou o 3º ano?')
for k,i in enumerate((1,2)):
    x=k*540;KK=[[('Matemática',110),('Português',82),('Ens. Religioso',38),('Ciências',21),('História',20),('Geografia',20)],[('Português',76),('Matemática',66),('Geografia',25),('Ciências',23),('História',21),('Ens. Religioso',15)]][k]
    h+=tx(x+20,196,500,110,104,'titan-one','#fff',f'{O[i]} ano')+tx(x+20,300,500,64,50,'titan-one','#ffe45c',f'{PG[i]} páginas')+S(['2-08','3-30'][k],x+70,384,400,-2 if k==0 else 2)+d(x+20,900,500,196,'background:rgba(255,255,255,.95);border-radius:20px')+''.join(tx(x+34+(q%2)*240,906+(q//2)*62,240,60,25,'poppins','#111',f'{a} <b style="color:{C[i]}">{b}</b>',al='l',wt=700) for q,(a,b) in enumerate(KK))+tx(x+10,1102,520,62,27,'poppins','#fff',['+ 4 bônus: fichas de leitura e mais','+ 3 bônus: tabuada e mais'][k],wt=700)
A['24']=('#111',h+ft('#111','#fff','#ffe45c','#111','titan-one'),LG)
# 25 4º x 5º diagonal
h=d(0,0,1080,1170,f'background:{C[4]}')+d(0,0,1080,1170,f'background:{C[3]};clip-path:polygon(0 0,100% 0,100% 38%,0 64%)')+tx(30,20,1020,110,86,'chango','#fff','4º ou 5º ano?')+tx(30,126,1020,56,38,'poppins','#fff','Nessa fase a cobrança sobe. O material também:',wt=700)
h+=S('4-31',30,214,430,-4)+tx(490,206,570,110,150,'chango','#fff','265',al='l')+tx(490,326,570,56,42,'chango','#5a2b00','páginas no 4º ano',al='l')+tx(490,386,570,130,32,'poppins','#fff','Frações, fábulas, medidas, dezena de milhar, cadeia alimentar e mapas',al='l',wt=700,ex='line-height:1.25')
h+=S('5-18',610,560,430,4)+tx(30,840,560,110,150,'chango','#fff','289',al='l')+tx(30,960,560,56,42,'chango','#ffe45c','páginas no 5º ano',al='l')+tx(30,1020,530,140,29,'poppins','#fff','Tempos verbais, decimais, plano cartesiano, frações equivalentes e ciclo da água',al='l',wt=700,ex='line-height:1.25')
A['25']=(C[4],h+ft('#fff','#111',C[4],'#fff','chango'),LG)
# 26 enquete
h=d(0,0,1080,1170,'background:linear-gradient(160deg,#ff5f8f,#ff9a3d)')+five(20,['37','18','44','20','19'],200,lab=False,x0=18)+d(70,250,940,800,'background:#fff;border-radius:46px;box-shadow:0 24px 44px rgba(0,0,0,.35)')+tx(100,266,880,150,62,'tilt-warp','#222','Vai dar aula de 1º ao 5º ano? Vota aqui:','line-height:1.1')
W=[876,415,372,265,289]
for i in range(5):
    y=428+i*120;h+=d(110,y,860,104,f'background:{L[i]};border-radius:26px;overflow:hidden')+d(110,y,round(860*W[i]/876),104,f'background:{C[i]};border-radius:26px')+(tx(138,y,360,104,52,'tilt-warp','#fff',f'{O[i]} ano',al='l') if i in(0,1,2) else tx(138,y,220,104,46,'tilt-warp','#fff',f'{O[i]} ano',al='l'))+tx(600,y,346,104,42,'poppins','#fff' if i==0 else '#222',f'{PG[i]} páginas',al='r',wt=700)
h+=tx(40,1062,1000,96,36,'poppins','#fff','Qualquer resposta ganha: 6 matérias, códigos BNCC e tudo editável',wt=700,ex='line-height:1.2')
A['26']=('#ff7a5f',h+ft('#fff','#222','#ff5f8f','#fff','tilt-warp'),LG)
# 27 semana
DI=[('SEG','Português','1-34','1º ano'),('TER','Matemática','2-27','2º ano'),('QUA','Ciências','3-32','3º ano'),('QUI','Geografia','4-45','4º ano'),('SEX','Matemática','5-27','5º ano')]
h=tx(24,16,1032,170,74,'righteous','#fff','Vai dar aula de 1º ao 5º ano? A semana já está pronta','line-height:1.08')
for i,(a,b,n,o) in enumerate(DI):
    y=[0,60,0,60,0][i]
    if i<3:x,yy,w=[24,372,720][i],206,336
    else:x,yy,w=[24,372][i-3],690,336
    h+=d(x,yy,w,464,'background:#fff;border-radius:18px;box-shadow:0 10px 18px rgba(0,0,0,.3)')+d(x,yy,w,62,f'background:{C[i]};border-radius:18px 18px 0 0')+tx(x+14,yy+2,110,58,40,'righteous','#fff',a,al='l')+tx(x+120,yy+2,w-134,58,29,'poppins','#fff',b,al='r',wt=700)+d(x+10,yy+70,w-20,384,f"background:url('p/{n}.jpg') top center/100% no-repeat;border-radius:8px")+chip(x+w-124,yy+404,116,o,C[i],'#fff',24,46,ex='padding:0;')
h+=d(720,690,336,464,'background:#ffd21f;border-radius:18px')+tx(734,704,308,120,100,'righteous','#17324d','2.000')+tx(734,820,308,90,36,'poppins','#17324d','páginas e ainda sobra',wt=700,ex='line-height:1.15')+tx(734,920,308,224,30,'poppins','#17324d','também História, Ensino Religioso e 20 bônus, com BNCC',wt=600,ex='line-height:1.3')
A['27']=('#17324d',h+ft('#fff','#17324d',C[0],'#fff','righteous'),LG)
# 28 tabela
h=tx(24,18,1032,170,78,'bricolage-grotesque','#111','Vai dar aula de 1º ao 5º ano? Confere aqui:','line-height:1.05')+d(24,206,1032,570,'background:#fff;border-radius:20px;box-shadow:0 12px 24px rgba(0,0,0,.15)')
for i in range(5):h+=d(350+i*140,216,132,76,f'background:{C[i]};border-radius:14px')+tx(350+i*140,216,132,76,46,'bricolage-grotesque','#fff',O[i])
for k,m in enumerate(M):
    y=300+k*66;h+=(d(34,y,1012,62,'background:#f2f4f7;border-radius:10px') if k%2==0 else '')+tx(48,y,300,62,31,'poppins','#111',m,al='l',wt=600)+''.join(f'<svg style="position:absolute;left:{394+i*140}px;top:{y+9}px" width=44 height=44 viewBox="0 0 24 24" fill="none" stroke="{C[i]}" stroke-width="4.5"><path d="M4 13l5 5L20 6"/></svg>' for i in range(5))
h+=tx(48,700,300,66,33,'poppins','#111','Páginas',al='l',wt=700)+''.join(tx(350+i*140,700,132,66,48,'bricolage-grotesque',C[i],str(PG[i])) for i in range(5))
h+=five(800,['23','60','05','30','25'],200,lab=False,x0=18)+chip(110,1092,860,'+ códigos BNCC, 20 bônus e tudo editável','#111','#fff',34,66)
A['28']=('#d9f0a3',h+ft('#111','#fff','#d9f0a3','#111','bricolage-grotesque'),LG)
# 29 perguntas da professora
Q=[('Tem do 1º ano?','Tem: 876 páginas'),('E do 3º?','Tem: 372 páginas'),('Todas as matérias?','As 6 matérias'),('Com BNCC?','Em todos os anos'),('Dá para editar?','100% editável'),('E bônus?','São 20')]
h=tx(24,16,1032,100,70,'rocknroll-one','#fff','"Vou dar aula de 1º ao 5º..."')
for k,(a,b) in enumerate(Q):
    y=130+k*124;h+=d(24,y,300,54,'background:#fff;border-radius:27px 27px 27px 4px')+tx(36,y,276,54,28,'poppins','#111',a,wt=700)+d(110,y+58,400,60,'background:#ffe45c;border-radius:30px 30px 4px 30px')+tx(122,y+58,376,60,35,'rocknroll-one','#111',b)
h+=S('4-29',540,130,500,3)+S('1-21',560,650,300,-4)+S('5-33',760,680,290,5)+tx(24,890,510,130,46,'rocknroll-one','#ffe45c','Pode perguntar. A resposta é sim.','line-height:1.15')+tx(24,1024,510,136,33,'poppins','#fff','+ de 2.000 páginas para a turma que cair para você',wt=700,ex='line-height:1.25')
A['29']=('#0b7a4b',h+ft('#ffe45c','#111','#0b7a4b','#fff','rocknroll-one'),LG)
# 30 gabarito de prova / múltipla escolha gigante
h=tx(24,20,1032,170,78,'ultra','#111','Vai dar aula de 1º ao 5º ano?','line-height:1.08')
op=[('a','Montar tudo do zero no domingo',0),('b','Procurar folha por folha na internet',0),('c','Abrir os Kits: + de 2.000 páginas prontas',1)]
for k,(a,b,c) in enumerate(op):
    y=214+k*112;h+=d(30,y,1020,100,f'background:{"#17a354" if c else "#fff"};border-radius:18px;box-shadow:0 6px 12px rgba(0,0,0,.18)')+d(48,y+14,72,72,f'background:{"#fff" if c else "#111"};border-radius:50%')+tx(48,y+14,72,72,42,'poppins','#17a354' if c else '#fff',a,wt=700)+tx(144,y,890,100,39,'poppins','#fff' if c else '#777',b,'text-decoration:line-through' if not c else '',al='l',wt=700)
h+=S('2-08',20,570,370,-4)+S('4-16',690,570,370,4)+S('1-19',355,560,370,0)+d(0,1064,1080,106,'background:#111')+tx(20,1068,1040,98,36,'poppins','#fff','6 matérias em cada ano · códigos BNCC · 20 bônus',wt=700)
A['30']=('#ffb6d5',h+ft('#fff','#111','#17a354','#fff','ultra'),LG)
if __name__=='__main__':run(A,'K',sys.argv[1:])
