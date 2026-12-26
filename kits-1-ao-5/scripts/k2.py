from base import *
import sys
# 11 cinco portas
D=['12','27','20','16','18']
h=d(0,900,1080,270,'background:#c98b52')+tx(30,24,1020,180,76,'fredoka','#1d2b53','Prof, atrás de qual porta está a sua turma?','line-height:1.12')
for i in range(5):
    x=16+i*212;h+=d(x,236,200,700,f'background:#fff;border-radius:16px 16px 0 0;box-shadow:0 10px 20px rgba(0,0,0,.25)')+d(x+10,248,180,688,f'background:{C[i]};border-radius:12px 12px 0 0')+tx(x+10,256,180,96,74,'fredoka','#fff',O[i])+tx(x+10,342,180,46,34,'fredoka','#fff','ano')+S(f'{i+1}-{D[i]}',x+16,404,168)+tx(x+10,652,180,76,62,'fredoka','#fff',str(PG[i]))+tx(x+10,722,180,38,29,'poppins','#fff','páginas',wt=700)+tx(x+10,776,180,140,23,'poppins','#fff','<br>'.join(T[i][q] for q in (0,1,5)) if i!=2 else 'Interpretação<br>Multiplicação<br>Mapas',wt=600,ex='line-height:1.5')+d(x+162,908,18,18,'background:#ffd21f;border-radius:50%')
h+=tx(30,960,1020,90,56,'fredoka','#fff','Em todas: material pronto')+tx(30,1052,1020,96,33,'poppins','#fff','Português, Matemática, Ciências, História, Geografia e Ensino Religioso',wt=600,ex='line-height:1.25')
A['11']=('#bfe8ff',h+ft('#1d2b53','#fff','#ffd21f','#111','fredoka'),LG)
# 12 número gigante
h=tx(30,20,1020,130,54,'archivo-black','#fff','Vai dar aula de 1º ao 5º ano? Você vai precisar de:','line-height:1.15')+tx(0,140,1080,330,330,'anton','#ffe600','+2.000','letter-spacing:-6px;white-space:nowrap')+tx(30,476,1020,84,62,'archivo-black','#fff','atividades em páginas'.replace('atividades em ',''))
h+=S('2-08',-20,600,330,-5)+S('5-26',750,600,330,5)+S('1-21',190,580,360,-2)+S('4-30',540,580,360,2)+d(0,1064,1080,106,'background:#ffe600')+tx(20,1070,1040,94,35,'archivo-black','#111','6 matérias · 20 bônus · códigos BNCC')
A['12']=('#e4002b',h+ft('#111','#fff','#ffe600','#111','archivo-black'),LG)
# 13 régua
h=tx(250,24,806,270,86,'baloo-2','#0b3d2e','Vai dar aula de 1º ao 5º ano? Olha a pilha!','line-height:1.05')+tx(270,310,770,130,39,'poppins','#0b3d2e','Mais de 2.000 páginas prontas, em 6 matérias, com 20 bônus',wt=700)
for i in range(5):
    x=20+i*211;H=round(600*PG[i]/876);y=1080-H
    h+=S(f'{i+1}-{["35","08","20","31","21"][i]}',x,y-270,196)+d(x-4,y,204,H,f'background:repeating-linear-gradient(0deg,#fff 0 6px,{C[i]} 6px 9px);border-radius:6px;box-shadow:0 8px 16px rgba(0,0,0,.3)')+d(x+10,1080-150,176,136,f'background:{C[i]};border-radius:14px')+tx(x+12,936,172,76,70,'baloo-2','#fff',str(PG[i]))+tx(x+12,1010,172,46,30,'poppins','#fff','páginas',wt=700)+tx(x,1086,196,70,48,'baloo-2','#0b3d2e',f'{O[i]} ano')
A['13']=('#ffd9a0',h+ft('#0b3d2e','#fff','#e63e7b','#fff','baloo-2'),LG)
# 14 bilhetes
N=['#ff9ec4','#a8ec9d','#8fd3ff','#ffc46b','#d3b1ff']
def nota(i,x,y,r,w=330,hh=330):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{hh}px;transform:rotate({r}deg);background:{N[i]};box-shadow:0 12px 18px rgba(0,0,0,.28)">'+tx(14,10,w-28,84,72,'gochi-hand','#222',f'{O[i]} ano?')+tx(14,96,w-28,60,50,'gochi-hand','#b0103f',f'{PG[i]} páginas')+tx(14,160,w-28,162,37,'gochi-hand','#222','<br>'.join([['Sílabas','Contagem','Corpo humano'],['Caça-palavras','Dinheiro','Plantas'],['Interpretação','Multiplicação','Planeta Terra'],['Fábulas','Frações','Mapas'],['Tempos verbais','Decimais','Ciclo da água']][i]),'line-height:1.25')+'</div>'
h=S('4-31',300,300,480)+tx(30,18,1020,130,96,'gochi-hand','#222','Vai dar aula para qual ano?')+tx(30,146,1020,70,44,'gochi-hand','#444','Deixei um recado para cada uma de vocês:')
h+=nota(0,24,232,-4)+nota(1,376,222,2)+nota(2,726,236,4)+nota(3,24,800,3)+nota(4,726,800,-3)+S('1-20',24,560,1,0,'display:none')
A['14']=('#e9dcc6',h+chip(330,1086,424,'6 matérias em cada ano','#222','#fff',31,64)+ft('#222','#fff','#ff9ec4','#111','gochi-hand'),LG)
# 15 busca
h=tx(30,30,1020,90,50,'poppins','#111','O que toda professora digita nessa época:',wt=700)+d(40,130,1000,96,'background:#fff;border:4px solid #2b6be4;border-radius:50px')+f'<svg style="position:absolute;left:68px;top:154px" width=50 height=50 viewBox="0 0 24 24" fill="none" stroke="#2b6be4" stroke-width="3"><circle cx=10 cy=10 r=7 /><path d="M15 15l7 7"/></svg>'+tx(136,136,880,84,44,'poppins','#111','vou dar aula de<span style="color:#2b6be4">|</span>',al='l',wt=600)
h+=d(40,240,1000,462,'background:#fff;border-radius:28px;box-shadow:0 12px 26px rgba(0,0,0,.14)')+''.join(tx(76,254+i*88,610,82,45,'poppins','#111',f'vou dar aula de <b style="color:{C[i]}">{O[i]} ano</b>',al='l',wt=500)+chip(740,266+i*88,270,f'{PG[i]} páginas',C[i],'#fff',31,58) for i in range(5))
h+=five(726,['04','25','11','39','33'],196,lab=False)+tx(20,1012,1040,64,42,'poppins','#111','Achou. Os 5 anos no mesmo lugar.',wt=700)+tx(20,1076,1040,84,30,'poppins','#444','Português, Matemática, Ciências, História, Geografia e Ensino Religioso',wt=600,ex='line-height:1.25')
A['15']=('#eef3fb',h+ft('#2b6be4','#fff','#ffd21f','#111','poppins'),LG)
# 16 folha gigante circulada
h=S('4-31',300,190,680,3)+S('1-02',30,300,420,-5)+tx(24,14,1032,160,74,'permanent-marker','#fff','Vai dar aula de 1º ao 5º ano? Tira cópia desta!','line-height:1.08')+chip(40,926,390,'1º ano: corpo humano','#e63e7b','#fff',29,58)+chip(700,1000,350,'4º ano: simetria','#f28a16','#111',27,58)+d(0,1072,1080,98,'background:#fff36b')+tx(20,1076,1040,90,42,'permanent-marker','#111','e das outras 2.000 páginas também')
A['16']=('#5b2fc9',h+ft('#111','#fff','#fff36b','#111','permanent-marker'),LG)
# 17 placas de estrada
h=d(0,0,1080,1170,'background:linear-gradient(#8fd0f5 0 62%,#6fbf5a 62%)')+tx(24,20,1032,170,72,'alfa-slab-one','#103a5c','Professora, sua turma fica para qual lado?','line-height:1.05')+d(516,200,48,960,'background:#7a5230')
import math
for i in range(5):
    y=210+i*166;l=i%2
    x=40 if l else 330
    sh=('polygon(8% 0,100% 0,100% 100%,8% 100%,0 50%)' if l else 'polygon(0 0,92% 0,100% 50%,92% 100%,0 100%)')
    h+=d(x,y,710,146,f'background:{C[i]};clip-path:{sh}')+tx(x+(66 if l else 24),y+8,236,130,58,'alfa-slab-one','#fff',f'{O[i]} ano',al='l')+tx(x+(300 if l else 262),y+12,370,66,50,'alfa-slab-one','#fff',f'{PG[i]} páginas',al='l')+tx(x+(300 if l else 262),y+76,380,58,26,'poppins','#fff',[ 'Sílabas, contagem, corpo humano','Pontuação, dinheiro, plantas','Interpretação, multiplicação','Fábulas, frações, mapas','Tempos verbais, decimais'][i],al='l',wt=600,ex='line-height:1.15')
    n=['1-13','2-24','3-30','4-47','5-18'][i]
    h+=S(n,(800 if l else 40),y-46 if i else y-10,240,(4 if l else -4))
h+=chip(120,1062,840,'Qualquer caminho: 6 matérias, BNCC, editável','#103a5c','#fff',33,76)
A['17']=('#8fd0f5',h+ft('#103a5c','#fff','#ffd21f','#111','alfa-slab-one'),LG)
# 18 lousa
h=d(20,20,1040,1130,'background:#22463a;border:18px solid #a86a38;border-radius:14px;box-sizing:border-box')+tx(60,50,960,86,66,'cabin-sketch','#fff','O que você vai ensinar este ano?')
for i in range(5):
    x=52+(i%2)*494;y=150+(i//2)*326
    cc=['#ffb3cf','#b4f0bd','#a9d4ff','#ffd08a','#dcc3ff'][i]
    h+=tx(x,y,480,62,56,'cabin-sketch',cc,f'{O[i]} ano · {PG[i]} pág.',al='l')+ul(x,y+64,480,T[i][:3]+[T[i][3]+' · '+T[i][5]],38,'#fff','cabin-sketch',54,'-',cc,400)
h+=S('5-32',600,790,250,3)+S('2-10',790,790,230,-4)
A['18']=('#d9c3a3',h+ft('#22463a','#fff','#ffd08a','#111','fredoka'),LG)
# 19 bingo
co=[['Sílabas','Contagem','Corpo humano','Dezena','Profissões'],['Pontuação','Dinheiro','Plantas','Cantigas','Linha do tempo'],['Interpretação','Multiplicação','KITS','Planeta Terra','Tabuada'],['Frações','Fábulas','Mapas','Simetria','Cadeia alimentar'],['Decimais','Tempos verbais','Ciclo da água','Plano cartesiano','Substantivos']]
it=[co[k%5][k//5] for k in range(25)]
mk={0,6,18,24,1,10,14,16,8,22}
h=tx(20,14,1040,100,82,'bungee','#fff','Bingo da prof!')+tx(20,112,1040,56,37,'poppins','#fff','Vai dar aula de 1º ao 5º ano? Marque o que vai ensinar:',wt=700)+d(30,180,1020,744,'background:#fff;border-radius:22px;box-shadow:0 14px 28px rgba(0,0,0,.3)')
for i in range(5):h+=tx(46+i*199,188,192,92,68,'bungee',C[i],O[i])
for k,t in enumerate(it):
    x=46+(k%5)*199;y=284+(k//5)*126;g=k==12
    h+=d(x,y,192,120,f'background:{"#ffd21f" if g else L[k%5]};border-radius:10px')+(d(x+42,y+6,108,108,f'background:{C[k%5]};opacity:.30;border-radius:50%') if k in mk and not g else '')+tx(x+3,y,186,120,46 if g else 25,'bungee' if g else 'poppins','#111',t,'line-height:1.1',wt=700)
h+=tx(30,934,610,120,54,'bungee','#fff','Bateu! Está tudo nos kits',al='l',ex='line-height:1.05')+tx(30,1058,610,96,33,'poppins','#fff','+ de 2.000 páginas prontas, com 20 bônus',al='l',wt=700)+S('3-56',650,936,200,-4)+S('5-23',850,936,200,4)
A['19']=('#0aa3a3',h+ft('#fff','#111','#e63e7b','#fff','bungee'),LG)
# 20 cardápio
h=d(30,24,650,1126,'background:#fffaf0;border:4px double #7b1e2b;box-sizing:border-box')+tx(50,40,610,54,34,'playfair-display','#7b1e2b','Vai dar aula de 1º ao 5º ano?')+tx(50,92,610,100,88,'abril-fatface','#7b1e2b','Cardápio')
for i in range(5):
    y=200+i*164;h+=tx(60,y,330,64,48,'abril-fatface','#222',f'{O[i]} ano',al='l')+tx(340,y+4,320,60,36,'abril-fatface','#7b1e2b',f'{PG[i]} páginas',al='r')+tx(60,y+64,600,84,29,'playfair-display','#333',', '.join(T[i][q] for q in (0,1,2,4)),al='l',ex='line-height:1.25')+(d(60,y+154,590,2,'background:#d8b98a') if i<4 else '')
h+=tx(50,1024,610,112,33,'abril-fatface','#7b1e2b','Acompanha: 6 matérias, códigos BNCC e 20 bônus','line-height:1.25')
h+=S('1-17',700,40,350,3)+S('3-52',706,470,350,-3)+S('5-21',700,900,350,2)
A['20']=('#7b1e2b',h+ft('#fffaf0','#7b1e2b','#7b1e2b','#fff','abril-fatface'),LG)
if __name__=='__main__':run(A,'K',sys.argv[1:])
