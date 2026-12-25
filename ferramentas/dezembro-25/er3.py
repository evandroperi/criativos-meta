from eng import *
A={}
def pecas(n,aula,ano):
    y=880
    return d(0,840,1080,400,'background:linear-gradient(transparent,rgba(0,0,0,.55))')+rot(im(f'{n}_p.jpg',44,y,488,None,0,'box-shadow:0 14px 40px rgba(0,0,0,.6);'),-2,'288px 1200px')+rot(im(f'{n}_a.jpg',548,y,488,None,0,'box-shadow:0 14px 40px rgba(0,0,0,.6);'),2,'792px 1200px')+tx(78,y-34,400,66,38,'poppins','#111',f'Plano da aula {aula}','background:#ffd21f;border-radius:33px;box-shadow:0 8px 16px rgba(0,0,0,.4)',wt=700)+tx(602,y-34,400,66,38,'poppins','#fff',f'Atividade {aula}','background:#e0245e;border-radius:33px;box-shadow:0 8px 16px rgba(0,0,0,.4)',wt=700)+d(0,1208,1080,142,'background:#fff;z-index:5')+'<div style="position:absolute;z-index:6;left:0;top:0">'+tx(30,1216,1020,68,58,'dm-serif-display','#111','Ensino Religioso, 1º ao 5º ano')+tx(30,1284,1020,54,36,'poppins','#444','360 aulas prontas, cada uma com <b style="color:#111;font-weight:700">plano + atividade</b>',wt=500)+'</div>'
rot=lambda b,r,o:f'<div style="position:absolute;left:0;top:0;width:0;height:0"><div style="position:absolute;transform:rotate({r}deg);transform-origin:{o};left:0;top:0;width:1080px;height:1350px">{b}</div></div>'
H=lambda x,y,w,h,s,c,t,al='l':tx(x,y,w,h,s,'dm-serif-display',c,t,'text-shadow:0 4px 22px rgba(0,0,0,.55);line-height:1.02',al=al)
esc=d(0,0,1080,420,'background:linear-gradient(rgba(0,0,0,.62),transparent)')
LG=logo('right:28px','top:28px',60)
A[72]=('#0a0a14',im('x_noite.jpg',0,-330,1080,1350)+esc+H(44,40,780,290,100,'#fff','A noite estava<br>presa dentro<br>deste caroço.')+pecas('noite',35,5),LG)
A[73]=('#1b1a1a',im('x_mandala.jpg',0,-20,1080,1350)+d(0,0,1080,360,'background:linear-gradient(rgba(0,0,0,.75) 40%,transparent)')+H(44,36,790,240,92,'#fff','Eles levam dias<br>para fazer. Por que<br>desmancham tudo?')+pecas('mandala',37,4),LG)
mir=lambda n,x,y,w,h:im(n,x-w+1,y,w,h,0,'transform:scaleX(-1);-webkit-mask-image:linear-gradient(transparent,#000 14%);')+im(n,x,y,w,h,0,'-webkit-mask-image:linear-gradient(transparent,#000 14%);')+im(n,x+w-1,y,w,h,0,'transform:scaleX(-1);-webkit-mask-image:linear-gradient(transparent,#000 14%);')
A[74]=('SKY',mir('x_galinha.jpg',151,262,778,972)+H(44,34,800,250,88,'#10333a','Por que esta galinha<br>está na aula de<br>Ensino Religioso?').replace('0 4px 22px rgba(0,0,0,.55)','none')+pecas('galinha',32,5),LG)
A[75]=('#050505',im('x_naocre.jpg',200,145,680,850,0,'-webkit-mask-image:radial-gradient(ellipse at 50% 50%,#000 55%,transparent 72%);')+H(44,34,820,240,104,'#fff','“Profe, e quem não<br>acredita em Deus?”')+pecas('naocre',62,4),LG)
A[76]=('WALL',mir('x_vaca.jpg',81,155,918,1147)+H(44,34,800,250,96,'#0d2c48','Por que ela é<br>sagrada para<br>tanta gente?').replace('0 4px 22px rgba(0,0,0,.55)','none')+pecas('vaca',36,2),LG)
A[77]=('#0a0706',im('x_vitral.jpg',120,225,840,1050,0,'-webkit-mask-image:linear-gradient(90deg,transparent,#000 14%,#000 86%,transparent),linear-gradient(transparent,#000 6%);-webkit-mask-composite:source-in;')+H(44,34,800,190,100,'#fff','Esta janela<br>já foi um livro.')+pecas('vitral',27,4),LG)
from PIL import Image
def top(n):m=Image.open(f'w/{n}');return '#%02x%02x%02x'%m.getpixel((810,8))
A[74]=(top('x_galinha.jpg'),)+A[74][1:];A[76]=(top('x_vaca.jpg'),)+A[76][1:]
if __name__=='__main__':run(A,'ER',[int(x) for x in sys.argv[1:]])
