import sys
_a=sys.argv;sys.argv=['x','zz'];exec(open('k4.py').read().split('# 31 levanta')[0]);sys.argv=_a;A={}
LL='lilita-one'
def mini(y,sets,band,by=None,it=25,h=None):
    h=h or 1160-y;o=d(0,by or y+40,1080,1170-(by or y+40),f'background:{band}')
    for i in range(5):
        x=12+i*212;o+=d(x,y,206,h,f'background:{C[i]};border-radius:20px;box-shadow:0 6px 16px rgba(0,0,0,.25)');n=len(sets[i]);hh=(h-16)/n
        for k,t in enumerate(sets[i]):o+=tx(x+8,round(y+8+k*hh),190,round(hh),it,'poppins','#fff',t,('border-top:2px solid rgba(255,255,255,.35);' if k else '')+'line-height:1.1',wt=600)
    return o
# 41 bichos
A['41']=('#6fe5dc',ph('n10',-170)+tx(36,34,720,120,104,LL,'#0b3b46','Qual deles',al='l')+tx(36,148,720,120,92,LL,'#e02d6f','é a sua turma?',al='l')+tx(38,276,640,100,34,'poppins','#0b3b46','Do pintinho do 1º ano<br>à lhama do 5º, tem kit.',al='l',wt=600,ex='line-height:1.25')+cols(908,s((1,),(1,),(2,),(1,),(5,)),band='#0b3b46',by=985)+ft('#0b3b46','#fff','#ffd21f','#0b3b46',LL),LG)
# 42 picolés
h=ph('n11',-140)+tx(30,24,1020,96,80,LL,'#7a1247','Qual sabor')+tx(30,114,1020,96,80,LL,'#e63e7b','é o da sua turma?')
for i,x in enumerate([120,328,540,752,958]):
    q='text-shadow:0 3px 8px rgba(0,0,0,.45)';h+=tx(x-86,478,172,56,46,LL,'#fff',f'{O[i]} ano',q)+tx(x-86,540,172,84,74,LL,'#fff',str(PG[i]),q)+tx(x-86,622,172,40,29,'poppins','#fff','páginas',q,wt=700)
A['42']=('#fdf97c',h+mini(872,s((0,1,2,5),(1,2,4,5),(0,2,4,5),(0,1,2,5),(1,2,3,5)),'#7a1247')+ft('#7a1247','#fff','#fdf97c','#7a1247',LL),LG)
# 43 máquina
h=ph('n12',-20)
for i in range(5):
    y=[150,337,520,706,890][i]-20;h+=d(240,y-14,474,124,f'background:{C[i]};border-radius:12px;box-shadow:0 5px 12px rgba(0,0,0,.45)')+tx(256,y-8,442,60,46,LL,'#fff',f'{O[i]} ano: {PG[i]} páginas')+tx(256,y+50,442,50,25,'poppins','#fff',', '.join([['Sílabas','contagem','família'],['Pontuação','plantas','cantigas'],['Interpretação','multiplicação'],['Frações','medidas','mapas'],['Tempos verbais','ciclo da água']][i]),wt=600)+tx(803,[222,388,550,712,876][i]-60,80,80,46,LL,'#fff',O[i],'text-shadow:0 2px 6px rgba(0,0,0,.6)')
A['43']=('#0b7a86',h+d(0,1040,1080,130,'background:#ffd21f')+tx(20,1046,1040,118,72,LL,'#7d1116','Aperte o ano da sua turma')+ft('#7d1116','#fff','#ffd21f','#7d1116',LL),LG)
# 44 cafés
A['44']=('#f0e7dc',ph('n13',-130)+tx(36,30,1008,96,76,LL,'#4a2a12','Cada turma pede um café.')+tx(36,122,1008,96,76,LL,'#8a3fd6','O kit já vem pronto.')+tx(36,226,700,110,34,'poppins','#4a2a12','Do cafezinho do 1º ano<br>ao balde do 5º.',al='l',v='t',wt=600,ex='line-height:1.3')+cols(850,s((1,2,5),(1,2,4),(0,2,4),(1,2,5),(1,3,5)),band='#4a2a12')+ft('#4a2a12','#fff','#ffd21f','#4a2a12',LL),LG)
# 45 bonecas
A['45']=('#ea0a1c',ph('n14',-235)+tx(24,18,1032,92,72,LL,'#fff','Dentro de uma professora')+tx(24,104,1032,100,86,LL,'#ffe14d','cabem 5 turmas.')+cols(850,s((1,2,5),(1,2,5),(1,2,5),(1,2,4),(1,2,5)),band='#6d0410')+ft('#fff','#1c1c1c','#ea0a1c','#fff',LL),LG)
# 46 monstrinhos
A['46']=('#eefc8b',ph('n15',-150)+tx(30,36,1020,124,108,'titan-one','#3b1470','Este ano o bicho')+tx(30,160,1020,124,108,'titan-one','#e02d6f','não vai pegar.')+tx(30,290,1020,56,38,'poppins','#3b1470','Tem kit pronto do 1º ao 5º ano.',wt=700)+cols(860,s((1,2,4),(1,2,5),(1,2,4),(1,2,5),(1,2,5)),band='#3b1470')+ft('#3b1470','#fff','#eefc8b','#3b1470','titan-one'),LG)
# 47 emergência
h=ph('n16',-60)+tx(160,84,760,62,54,'anton','#fff','EM CASO DE TURMA NOVA,')+tx(160,146,760,64,54,'anton','#ffe14d','ABRA O KIT')
for i,x in enumerate([298,408,518,632,738]):
    h+=tx(x-50,384,100,60,46,'anton','#fff',O[i])+tx(x-50,438,100,34,25,'poppins','#fff','ano',wt=700)+f'<div style="position:absolute;left:{x-50}px;top:490px;width:100px;height:420px;display:flex;align-items:center;justify-content:center"><div style="writing-mode:vertical-rl;transform:rotate(180deg);color:#fff;font-family:anton;font-size:62px;line-height:1;white-space:nowrap">{PG[i]} páginas</div></div>'
A['47']=('#b9babc',h+d(0,1036,1080,134,'background:#1c1c1c')+tx(20,1044,1040,58,36,'poppins','#fff','Português · Matemática · Ciências',wt=700)+tx(20,1100,1040,58,36,'poppins','#ffe14d','História · Geografia · Ensino Religioso',wt=700)+ft('#c4121b','#fff','#fff','#c4121b',LL),LG)
# 48 comprovante
cp='courier-prime';ln=lambda y:f'<div style="position:absolute;left:190px;top:{y}px;width:700px;border-top:5px dashed #222"></div>'
h='<div style="position:absolute;left:0;top:0;width:1080px;height:1170px;overflow:hidden">'+d(150,28,780,1200,'background:#fdfdf9;box-shadow:0 22px 50px rgba(0,0,0,.45)')
h+=tx(180,54,720,72,62,cp,'#111','CUPOM DA PROFESSORA',wt=700)+tx(180,124,720,42,31,cp,'#333','do 1º ao 5º ano, tudo pronto')+ln(184)
for i in range(5):
    y=204+i*126;h+=tx(190,y,430,62,50,cp,'#111',f'KIT {O[i]} ANO',al='l',wt=700)+tx(520,y,370,62,50,cp,C[i],f'{PG[i]} pág.',al='r',wt=700)+tx(190,y+58,700,42,30,cp,'#444',', '.join(T[i][k] for k in [(1,2,5),(1,4,5),(0,2),(1,2,5),(1,5)][i]).lower(),al='l')
h+=ln(842)+tx(190,858,400,90,66,cp,'#111','TOTAL',al='l',wt=700)+tx(400,858,490,90,66,cp,'#d9232e','+ de 2.000',al='r',wt=700)+tx(190,944,700,44,34,cp,'#111','páginas prontas, 6 matérias, 20 bônus',al='r')+tx(190,996,700,48,36,cp,'#111','DOMINGO À NOITE: LIVRE',wt=700)
random.seed(3);x=230;b=''
while x<850:
    w=random.choice([4,4,7,11]);b+=d(x,1056,w,100,'background:#111');x+=w+random.choice([4,6,9])
A['48']=('#ff3d7f',h+b+'</div>'+ft('#111','#fff','#ffd21f','#111',LL),LG)
# 49 exame de vista
an='archivo-black' if 'archivo-black' in FN else 'anton'
h=d(60,28,960,1112,'background:#fff;border-radius:18px;box-shadow:0 18px 44px rgba(0,0,0,.4)')
rows=[(44,250,250,'1º'),(280,180,176,'2º&nbsp;&nbsp;3º'),(452,140,128,'4º&nbsp;5º ANO'),(604,88,66,'876 415 372 265 289'),(694,52,42,'PÁGINAS EM CADA KIT'),(778,60,44,'PORTUGUÊS MATEMÁTICA'),(844,52,37,'CIÊNCIAS HISTÓRIA GEOGRAFIA'),(902,46,33,'ENSINO RELIGIOSO E 20 BÔNUS')]
for k,(y,hh,z,t) in enumerate(rows):h+=tx(110,y,860,hh,z,an,'#111',t,'white-space:nowrap')
h+=d(150,760,780,8,'background:#d9232e')+d(150,956,780,8,'background:#12a150')+tx(100,980,880,70,50,LL,'#d9232e','Enxergou a sua turma?')+tx(100,1050,880,66,36,'poppins','#111','O kit dela já está pronto.',wt=700)
A['49']=('#0f8f8a',h+ft('#ffd21f','#111','#111','#ffd21f',LL),LG)
# 50 botão
h=ph('n17',-50)+tx(36,30,760,130,118,'anton','#c4121b','NÃO APERTE',al='l')+tx(38,164,640,60,46,'poppins','#111','se a sua aula do ano',al='l',wt=700)+tx(38,220,560,60,46,'poppins','#111','inteiro já está pronta.',al='l',wt=700)
for i in range(5):h+=d(38,312+i*62,340,54,f'background:{C[i]};border-radius:14px')+tx(50,312+i*62,130,54,33,LL,'#fff',f'{O[i]} ano',al='l')+tx(180,312+i*62,186,54,26,'poppins','#fff',f'{PG[i]} páginas',al='r',wt=700)
h+=tx(400,700,280,90,64,LL,'#fff','5 KITS','text-shadow:0 4px 10px rgba(80,0,0,.8);transform:rotate(-3deg)')
A['50']=('#ffd91a',h+ft('#111','#fff','#c4121b','#fff',LL),LG)
run(A,'K',sys.argv[1:])
