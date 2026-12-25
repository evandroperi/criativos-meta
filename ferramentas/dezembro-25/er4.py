from er3 import *
from er3 import A as _;A={}
strip=lambda:d(0,1208,1080,142,'background:#fff;z-index:5')+'<div style="position:absolute;z-index:6;left:0;top:0">'+tx(30,1216,1020,68,58,'dm-serif-display','#111','Ensino Religioso, 1º ao 5º ano')+tx(30,1284,1020,54,36,'poppins','#444','360 aulas prontas, cada uma com <b style="color:#111;font-weight:700">plano + atividade</b>',wt=500)+'</div>'
lab=lambda x,y,w,t,c,f,s=36:tx(x,y,w,64,s,'poppins',f,t,f'background:{c};border-radius:32px;box-shadow:0 8px 16px rgba(0,0,0,.4)',wt=700)
def pB(n,a,y=560):
    s='box-shadow:0 16px 44px rgba(0,0,0,.6);'
    return rot(im(f'{n}_a.jpg',650,y,390,None,0,s),4,'845px 830px')+rot(im(f'{n}_p.jpg',520,y+130,390,None,0,s),-3,'715px 960px')+lab(700,y-24,340,f'Atividade {a}','#e0245e','#fff',34)+lab(500,y+112,340,f'Plano da aula {a}','#ffd21f','#111',34)+strip()
def pC(n,a,c1,f1,c2,f2):
    s='box-shadow:0 12px 34px rgba(0,0,0,.45);'
    return rot(im(f'{n}_p.jpg',44,890,488,None,0,s),-1.5,'288px 1200px')+rot(im(f'{n}_a.jpg',548,890,488,None,0,s),1.5,'792px 1200px')+lab(78,858,400,f'Plano da aula {a}',c1,f1,37)+lab(602,858,400,f'Atividade {a}',c2,f2,37)+strip()
def C(n,a,bg,fg,ft,t,s,cs,oy=0):
    return (bg,d(0,0,1080,600,'overflow:hidden',im(f'x_{n}.jpg',0,oy,1080,720))+d(0,585,1080,20,f'background:{bg}')+tx(40,612,1000,230,s,ft,fg,t,'line-height:1.05')+pC(n,a,*cs),LG)
A[78]=('#000',im('x_pangu.jpg',151,95,778,972,0,'-webkit-mask-image:radial-gradient(ellipse at 50% 50%,#000 60%,transparent 74%);')+H(44,34,820,230,104,'#fff','O céu e a terra<br>cabiam neste ovo.')+pecas('pangu',31,5),LG)
A[79]=(top('x_caixa.jpg'),im('x_caixa.jpg',60,10,960,1200,0,'-webkit-mask-image:linear-gradient(90deg,transparent,#000 10%,#000 90%,transparent);')+H(44,34,810,200,86,'#ffe9b8','A pessoa mais especial<br>da sala está aqui dentro.')+pecas('caixa',1,1),LG)
A[80]=('#2a1405',im('x_grio.jpg',-30,0,1120,1400)+H(600,150,450,360,96,'#ffe2a8','Este homem<br>é uma<br>biblioteca.')+pB('grio',56,590),LG)
A[81]=('#222',im('x_noe.jpg',0,0,1080,1350)+d(0,0,1080,340,'background:linear-gradient(rgba(0,0,0,.6),transparent)')+H(44,34,820,230,80,'#fff','Um casal de cada animal.<br>E o céu escurecendo.')+pecas('noe',5,5),LG)
A[82]=C('urucum',57,'#c1121f','#fff','alfa-slab-one','Esta fruta vira tinta.<br>E a tinta diz quem você é.',72,('#ffd21f','#111','#111','#fff'),-60)
A[83]=C('diwali',33,'#24106b','#ffcf4a','righteous','A noite em que a luz<br>vence a escuridão',92,('#ffcf4a','#24106b','#e0245e','#fff'),-90)
A[84]=('#333',im('x_aparecida.jpg',0,-85,1080,1350)+d(0,0,1080,300,'background:linear-gradient(rgba(20,20,45,.75),transparent)')+H(44,30,820,215,88,'#fff','Eles só queriam peixe.<br>O rio deu outra coisa.')+pecas('aparecida',13,5),LG)
A[85]=C('moises',4,'#ffd9a0','#0a3d4a','bagel-fat-one','E se o mar se abrisse<br>na sua aula?',98,('#0a3d4a','#fff','#e0542b','#fff'),-40)
A[86]=('#4a1408',im('x_mandioca.jpg',-90,0,1170,1462)+H(570,130,480,430,90,'#fff','Por que a<br>mandioca<br>tem nome<br>de menina?')+pB('mandioca',34,590),LG)
A[87]=C('silencio',21,'#eaf6ff','#0b3b5c','fredoka','Dois minutos de silêncio.<br>Com a turma inteira.',82,('#0b3b5c','#fff','#ff7a1a','#fff'),-110)
A[88]=('#04302e',im('x_karaja.jpg',0,-205,1080,1350)+esc+H(44,34,820,230,96,'#fff','Um povo inteiro vivia<br>no fundo deste rio.')+pecas('karaja',36,5),LG)
A[89]=C('anansi',62,'#10261a','#ffd76a','shrikhand','Esta aranha é a dona<br>de todas as histórias',84,('#ffd76a','#10261a','#ffffff','#10261a'),-30)
A[90]=('#e9cfa8',im('x_saudade.jpg',0,0,1080,1350)+H(190,40,640,320,100,'#5b2a10','Como se explica<br>saudade para<br>uma criança?').replace('0 4px 22px rgba(0,0,0,.55)','none')+pB('saudade',57,590),LG)
A[91]=C('tamaras',31,'#f26b1d','#fff','paytone-one','Por que eles esperam<br>o sol se pôr para comer?',76,('#fff','#7a2c00','#3a1405','#fff'),-60)
if __name__=='__main__':run(A,'ER',[int(x) for x in sys.argv[1:]])
