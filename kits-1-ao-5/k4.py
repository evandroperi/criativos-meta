import sys
from base import *
def ph(n,dy=0,ex=''):return f'<img src="{n}.jpg" style="position:absolute;left:0;top:{dy}px;width:1080px;{ex}">'
def cols(y,sets,h=None,w=206,step=212,x0=12,fn='lilita-one',ns=70,it=24,band='#1c1c1c',by=None):
    h=h or 1160-y;o=d(0,by or y+65,1080,1170-(by or y+65),f'background:{band}') if band else ''
    for i in range(5):
        x=x0+i*step;q=sets[i]
        o+=d(x,y,w,h,f'background:{C[i]};border-radius:20px;box-shadow:0 6px 16px rgba(0,0,0,.25)')+tx(x+4,y+6,w-8,58,46,fn,'#fff',f'{O[i]} ano')+tx(x+4,y+62,w-8,74,ns,fn,'#fff',str(PG[i]))+tx(x+4,y+130,w-8,34,27,'poppins','#fff','páginas',wt=700)
        n=len(q);yy=y+170;hh=(h-180)/n
        for k,t in enumerate(q):o+=tx(x+6,round(yy+k*hh),w-12,round(hh),it,'poppins','#fff',t,'line-height:1.12;'+('border-top:2px solid rgba(255,255,255,.35);box-sizing:border-box;' if k or n>3 else ''),wt=600)
    return o
T=[list(t) for t in T];T[4][2]='Frações'
s=lambda *a:[[T[i][k] for k in a[i]] for i in range(5)]
S1=s((1,2,5),(1,5,4),(0,2,4),(1,2,5),(1,3,5))
# 31 levanta a mão
A['31']=('#17c4d6',ph('n1',-10)+tx(30,18,1020,96,78,'lilita-one','#06333b','A sua turma,')+tx(30,106,860,96,78,'lilita-one','#fff','levanta a mão!','text-shadow:0 4px 0 #06333b')+cols(850,S1,band='#06333b')+ft('#fff','#1c1c1c','#e63e7b','#fff','lilita-one'),LG)
# 32 degraus
X=[(0,210,942,0),(210,202,1040,0),(414,212,800,1),(630,212,722,2),(846,234,545,3)]
h=ph('n2',-10)+tx(40,36,440,86,74,'lilita-one','#1b1147','Cada ano,',al='l')+tx(40,118,440,86,74,'lilita-one','#1b1147','um degrau.',al='l')+tx(40,212,440,150,33,'poppins','#1b1147','E um kit pronto<br>para cada um deles.',al='l',v='t',wt=600,ex='line-height:1.25')
for i,(x,w,y,m) in enumerate(X):
    if i==1:h+=tx(x+4,y,w-8,46,40,'lilita-one','#fff','2º ano')+tx(x+4,y+42,w-8,62,56,'lilita-one','#fff','415')+tx(x+4,y+98,w-8,28,22,'poppins','#fff','páginas',wt=700)
    else:
        c='#8a0f45' if i==0 else '#fff'
        h+=tx(x+4,y,w-8,52,44,'lilita-one',c,f'{O[i]} ano')+tx(x+4,y+50,w-8,74,68,'lilita-one',c,str(PG[i]))+tx(x+4,y+120,w-8,34,26,'poppins',c,'páginas',wt=700)
        L_=[[],[],[0,2,4],[1,2,5,0],[1,3,5,4,6]][i]
        if L_:
            hh=(1160-y-165)/len(L_)
            for k,q in enumerate(L_):h+=tx(x+10,round(y+165+k*hh),w-20,round(hh),25,'poppins','#fff',T[i][q],'border-top:2px solid rgba(255,255,255,.4);line-height:1.12',wt=600)
A['32']=('#f6ecdd',h+ft('#1b1147','#fff','#ffd21f','#1b1147','lilita-one'),LG)
# 33 folhas com o número do ano
from PIL import Image
import numpy as np
from scipy import ndimage
a=np.array(Image.open('n3.jpg').convert('RGB').resize((1080,1350))).astype(int)
m=(a.min(2)>225);m[950:]=0;l,n=ndimage.label(ndimage.binary_opening(m,iterations=3));bx=[]
for q in ndimage.find_objects(l):
    y0,y1,x0,x1=q[0].start,q[0].stop,q[1].start,q[1].stop
    if (x1-x0)>70 and y1-y0>100:bx.append((x0,y0,x1,y1))
bx.sort();print(bx)
dy=-60;h=ph('n3',dy)+tx(30,18,1020,90,72,'lilita-one','#fff','Qual número')+tx(30,100,1020,90,72,'lilita-one','#ffe14d','é o da sua turma?')
for i,(x0,y0,x1,y1) in enumerate(bx):h+=tx(x0+4,y0+dy+4,x1-x0-8,y1-y0-8,104,'lilita-one',C[i],O[i])
A['33']=('#f5454a',h+cols(820,s((0,1,2,5),(1,2,4,5),(0,2,4,5),(1,2,5,7) if 0 else (1,2,5,6),(1,2,0,5)),band='#7d1116')+ft('#fff','#1c1c1c','#17a354','#fff','lilita-one'),LG)
# 34 pulo
A['34']=('#1fa8fb',ph('n4',-100)+tx(20,8,1040,82,70,'titan-one','#fff','5 turmas.')+tx(20,84,1040,82,70,'titan-one','#ffe14d','5 kits prontos.')+cols(850,s((1,2,6),(1,2,6),(1,2,4),(1,2,5),(0,2,5)),band='#0a3f73',by=880)+ft('#0a3f73','#fff','#ffe14d','#0a3f73','titan-one'),LG)
# 35 mochilas
A['35']=('#fbd77c',ph('n5',-190)+tx(30,24,1020,84,66,'lilita-one','#4a2b00','O que tem na mochila')+tx(30,104,1020,84,66,'lilita-one','#d6286a','de cada ano?')+cols(672,s((0,1,2,4,5,7),(1,2,3,4,5,7),(0,1,2,4,5,7),(0,1,2,4,5,7),(0,1,2,3,4,5)),band='#4a2b00',by=930)+ft('#fff','#4a2b00','#d6286a','#fff','lilita-one'),LG)
# 36 a mesma aluna
A['36']=('#cbc6df',ph('n6',-130)+tx(30,24,1020,84,66,'baloo-2' if 'baloo-2' in FN else 'lilita-one','#2b1a55','A mesma aluna. 5 anos.')+tx(30,106,1020,84,58,'baloo-2' if 'baloo-2' in FN else 'lilita-one','#8a3fd6','Um kit para cada um deles.')+cols(780,s((0,1,2,5),(1,2,4,6),(0,2,4,5),(1,2,4,5),(1,2,3,5)),band='#2b1a55')+ft('#2b1a55','#fff','#ffd21f','#2b1a55','lilita-one'),LG)
# 37 professoras
A['37']=('#e5b84c',ph('n7',-170)+tx(30,22,1020,84,66,'lilita-one','#1c1c1c','Saiu a sua turma?')+tx(30,104,1020,84,60,'lilita-one','#a3134f','O kit dela já está pronto.')+cols(800,s((1,2,5,4),(1,2,4,5),(1,2,4,0),(1,2,5,6),(1,2,0,5)),band='#1c1c1c')+ft('#fff','#1c1c1c','#e63e7b','#fff','lilita-one'),LG)
# 38 espiando as folhas
g=lambda y,ns:''.join(S(f'{i+1}-{n}',14+i*212,y,204,0,'border:2px solid #ddd;box-sizing:border-box;') for i,n in enumerate(ns))
A['38']=('#fff',ph('n8',-310)+tx(30,344,1020,74,56,'lilita-one','#0b5a50','Espie o kit da sua turma')+g(424,['16','20','12','20','12'])+''.join(chip(14+i*212,722,204,f'{O[i]} ano',C[i],'#fff',36,54,'lilita-one',12)+tx(14+i*212,776,204,40,28,'poppins','#111',f'{PG[i]} páginas',wt=700) for i in range(5))+g(824,['20','12','32','28','24'])+d(0,1112,1080,58,'background:linear-gradient(rgba(255,255,255,0),#fff)')+ft('#0b5a50','#fff','#ffd21f','#0b5a50','lilita-one'),LG)
# 39 carteiras
A['39']=('#22386c',ph('n9',-215)+tx(30,26,1020,90,70,'lilita-one','#fff','5 turmas ocupadas,')+tx(30,112,1020,90,70,'lilita-one','#ffd21f','aula pronta para todas.')+cols(760,s((0,1,2,5),(0,1,2,4),(1,2,3,5),(0,1,2,5),(1,3,5,6)),band='#101d3d')+ft('#ffd21f','#101d3d','#101d3d','#ffd21f','lilita-one'),LG)
# 40 cada um fala
F=['Quero juntar sílabas!','Quero contar até 999!','Quero multi- plicar!','Quero ler mapas!','Quero decimais!'];F=['Hoje tem sílabas?','Hoje tem plantas?','Hoje tem tabuada?','Hoje tem mapas?','Hoje tem frações?']
F[2]='Hoje tem Brasil?';HY=[398,332,280,240,190]
h=ph('raw_criancas',40)+d(0,0,1080,41,'background:#fdd60e')+tx(20,16,760,90,70,'lilita-one','#1c1c1c','“Prô, hoje tem quê?”',al='l')
HY=[418,352,300,262,212]
for i in range(5):
    x=[14,212,424,628,852][i];y=HY[i]-112;h+=bal(x+4,y,196,92,'#fff',(x+86,y+86,x+122,y+86,x+104,y+112),22)+tx(x+8,y+4,188,84,30,'poppins',C[i],F[i],wt=700)
A['40']=('#fdd60e',h+cols(850,s((1,2,4),(1,2,4),(0,2,5),(1,2,5),(2,3,5)),band='#1c1c1c')+ft('#1c1c1c','#fff','#ffd21f','#1c1c1c','lilita-one'),LG)
run(A,'K',sys.argv[1:])
