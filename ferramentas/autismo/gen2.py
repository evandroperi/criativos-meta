import sys
S=open('/home/claude/aut/gen.py').read(); H,rest=S.split("A={}\n",1); exec(H)
_,run=rest.split("from playwright.sync_api",1)
A={}; LG={}
PC=['#ff2e63','#08d9d6','#ffde00','#8f43ee','#ff7b00','#21c063','#2d6cff','#ff8fc7','#c6f135','#ff4d4d','#00b8a9','#ffb400','#4cc9f0','#f15bb5','#9ef01a']
dots='radial-gradient(circle,rgba(255,255,255,.32) 22%,transparent 24%) 0 0/20px 20px,'
def tile(im,w,h,c,ih,txt=None,fs=22,ex='',f='archivo-black',tc='#111'):
    return f'<div style="width:{w}px;height:{h}px;background:{dots}{c};display:flex;flex-direction:column;align-items:center;justify-content:center;{ex}"><img src="{im}.png" style="height:{ih}px;max-width:{w-14}px;object-fit:contain">'+(f'<div style="font-family:{f};font-size:{fs}px;color:{tc};margin-top:6px;text-align:center;line-height:1.02">{txt}</div>' if txt else '')+'</div>'
def grid(cols,w,tiles,top=0,left=0,gap=0): return f'<div style="position:absolute;left:{left}px;top:{top}px;display:grid;grid-template-columns:repeat({cols},{w}px);gap:{gap}px">'+''.join(tiles)+'</div>'
def label(y,h,bg,big,mid,small,f,fg='#fff',bs=170,ms=46,x=140,bd='#fff',ss=33):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{1080-2*x}px;height:{h}px;box-sizing:border-box;background:{bg};border:12px solid {bd};border-radius:40px;box-shadow:0 20px 55px rgba(0,0,0,.55);color:{fg};text-align:center;display:flex;flex-direction:column;align-items:center;justify-content:center"><div style="font-family:{f};font-size:{bs}px;line-height:1">{big}</div><div style="font-family:{f};font-size:{ms}px;line-height:1.1;margin-top:8px">{mid}</div><div style="font-family:pop5;font-size:{ss}px;line-height:1.3;margin-top:14px">{small}</div></div>'+f'<div style="position:absolute;left:470px;top:{y+h-34}px;z-index:9">'+'<div style="background:#fff;border-radius:16px;padding:8px 12px;line-height:0;box-shadow:0 6px 16px rgba(0,0,0,.35)"><img src="logo.png" style="height:56px"></div></div>'
NOL=lambda i:LG.__setitem__(i,'')
band=lambda top,bg:f'<div style="position:absolute;left:0;top:{top}px;width:1080px;height:{1162-top}px;background:{bg}"></div>'
# 21 mural das 300 folhas
A[21]=('#6a11cb','<img src="w300.png" style="position:absolute;left:0;top:4px">'+label(330,430,'#ffde00','300','FOLHAS ADAPTADAS','Todas estão aqui atrás. Pode contar.','chango','#2b0b57',bs=190,ms=44,bd='#2b0b57')+foot('#2b0b57','#fff','#ffde00','#2b0b57','lilita-one')); NOL(21)
# 22 mural das 90 cenas
A[22]=('#111',grid(10,108,[tile(f'h{i}',108,129,PC[(i//6)%15],104) for i in range(90)])+label(345,430,'#111','90 CENAS','15 HISTÓRIAS DA ESCOLA','recreio, fila, prova, passeio, festa...<br>para ele saber o que esperar','titan-one','#fff',bs=128,ms=46,bd='#ffde00',ss=32)+foot('#ffde00','#111','#111','#ffde00','titan-one',sz=36)); NOL(22)
# 23 passo a passo
od=[0,1,2,3,9,4,5,6,7,8]
A[23]=('#fff',grid(6,180,[tile(f'p{r*6+c}',180,116,PC[(k*4+2)%15],98) for k,r in enumerate(od) for c in range(6)])+label(330,460,'#0057ff','10','PASSO A PASSO','ir ao banheiro, lavar as mãos, a fila,<br>o lanche, a hora de ir embora...','bagel-fat-one','#fff',bs=200,ms=66)+foot('#0057ff','#fff','#ffde00','#0b2a66','bagel-fat-one',sz=40)); NOL(23)
# 24 cartões: sentir x ajudar
FN_=['FELIZ','TRISTE','BRAVO','COM MEDO','PREOCUPADO','CANSADO','SURPRESO','CONFUSO','COM VERGONHA','ORGULHOSO','COM SONO','CALMO']
KN=['RESPIRAR','APERTAR A BOLINHA','ALONGAR','USAR O COBERTOR','CONTAR ATÉ 10','USAR O ABAFADOR','DESENHAR','OUVIR MÚSICA','BEBER ÁGUA','VER UM LIVRO','AMASSAR MASSINHA','CANTO CALMO']
tl=[]
for r in range(4):
    for c in range(6):
        j=r*3+c//2; face=(c+r)%2==0
        tl.append(tile(f'f{j}' if face else f'k{j}',180,212,'#ff5d8f' if face else '#19c3b2',140,FN_[j] if face else KN[j],19))
A[24]=('#fff',grid(6,180,tl)+band(848,'#ffe600')+T(48,872,76,'luckiest-guy','#111','24 CARTÕES')+T(50,962,42,'pop5','#111','<b style="background:#ff5d8f;padding:2px 14px;border-radius:10px">12 rosas</b> para mostrar o que sente.<br><b style="background:#19c3b2;padding:2px 14px;border-radius:10px">12 verdes</b> para escolher o que fazer.','line-height:1.6')+foot('#111','#fff','#ffe600','#111','luckiest-guy',sz=38)); LG[24]=logo('right:28px','top:872px')
# 25 o que acalma
A[25]=('#fff',grid(4,270,[tile(f'k{i}',270,290,PC[(i*7+3)%15],196,KN[i],23) for i in range(12)])+band(870,'#1d1147')+T(50,884,88,'shrikhand','#7df9ff','O que acalma ele?')+T(50,1012,40,'pop5','#fff','Ele escolhe 3 cartões<br>e guarda no canto calmo da sala.','line-height:1.4')+foot('#7df9ff','#1d1147','#1d1147','#7df9ff','lilita-one')); LG[25]=logo('right:28px','top:1020px')
# 26 do que ele gosta
GN=['TIRANOSSAURO','TRICERATOPS','BRAQUIOSSAURO','ESTEGOSSAURO','TREM A VAPOR','METRÔ','TREM-BALA','VAGÃO','TERRA','MARTE','SATURNO','JÚPITER','LEÃO','ELEFANTE','JACARÉ','MACACO','CARRO','ÔNIBUS','MOTO','CAMINHONETE']
GC=['#ff8a00','#ffde00','#ff2e93','#7b2ff2','#c6f135','#ff4d4d','#00c2ff','#ffb3d9','#8f43ee','#08d9d6','#ff5d8f','#ffde00','#21c063','#ff9f1c','#f15bb5','#4cc9f0','#ffde00','#8f43ee','#ff8a00','#08d9d6']
A[26]=('#fff',grid(4,270,[tile(f'g{i}',270,176,GC[i],124,GN[i],21) for i in range(20)])+band(880,'#0b3d2e')+T(50,896,84,'chango','#c6f135','Do que ele gosta?','font-size:70px;white-space:nowrap')+T(50,1000,41,'pop5','#fff','Escolha o tema e comece a aula por ele.<br>5 temas, 40 folhas de leitura e matemática.','line-height:1.4')+foot('#c6f135','#0b3d2e','#0b3d2e','#c6f135','chango',sz=31)); LG[26]=logo('right:22px','top:896px')
# 27 barulho
A[27]=('#fff',grid(4,270,[tile('ears',270,290,PC[(i*4+1)%15],240) if i!=6 else tile('k5',270,290,'#fff',240,None,ex='background:#fff;box-shadow:0 0 0 14px #111,0 0 60px rgba(0,0,0,.6);z-index:3;position:relative') for i in range(12)])+band(870,'#111')+T(50,886,72,'bowlby-one','#fff','Muito barulho?','white-space:nowrap')+T(50,986,50,'bowlby-one','#ffde00','Ele mostra o cartão.')+T(50,1066,36,'pop5','#fff','abafador, pausa, canto calmo e o guia da crise','line-height:1.4')+foot('#ff2e63','#fff','#fff','#ff2e63','bowlby-one',sz=31)); LG[27]=logo('right:28px','top:890px')
# 28 ache o cartão
o=[i for i in range(48) if i!=31]; import random; random.seed(11); random.shuffle(o); o.remove(13); o.insert(37,13)
tc=[f'<img src="c{i}.png" style="width:127px;height:154px;border-radius:10px">' for i in o]+['<div style="width:127px;height:154px;border-radius:10px;background:#fff;display:flex;align-items:center;justify-content:center"><img src="logo.png" style="width:112px"></div>']
A[28]=('#ff6a00',CT(26,66,'rubik-mono-one','#fff','ACHE O RECREIO')+CT(104,33,'pop5','#fff','Achou? É assim que ele vê o que vem depois.')+grid(8,127,tc,168,12,6)+foot('#111','#fff','#ff6a00','#fff','rubik-mono-one',sz=27)+'')
A[28]=(A[28][0],A[28][1]); NOL(28)
# 29 ele não falou, mas mostrou
A[29]=('#111',grid(4,270,[tile(f'f{i}',270,290,'#3a3a3a' if i!=4 else '#ffde00',208,FN_[i],26,'filter:grayscale(1) brightness(.62)' if i!=4 else 'z-index:3;position:relative;transform:scale(1.13);box-shadow:0 0 0 10px #fff,0 0 90px #ffde00',tc='#fff' if i!=4 else '#111') for i in [0,1,2,3,5,4,6,7,8,9,10,11]])+band(870,'#111')+T(50,896,88,'dm-serif-display','#fff','Ele não falou.')+T(50,992,88,'dm-serif-display','#ffde00','Mas mostrou.')+T(52,1098,33,'pop5','#ddd','12 emoções para ele apontar e o professor entender')+foot('#ffde00','#111','#111','#ffde00','dm-serif-display',sz=43)); LG[29]=logo('right:28px','top:900px')
# 30 tudo junto
mix=[f'g{i}' for i in range(20)]+[f'f{i}' for i in range(12)]+[f'k{i}' for i in range(12)]+['p7','p9','p18','p20','p25','p29','p23','p28','p48','p50','p51','p54','p55','p56','h0','h18','h28','h43','h51','h53','h60','h73','h78','h35','h45','h77','h15','h11']
mix=mix[:72]; random.seed(4); random.shuffle(mix)
hue=lambda r,c:f'hsl({(r*24+c*20)%360},92%,62%)'
A[30]=('#fff',grid(8,135,[tile(m,135,129,hue(i//8,i%8),104) for i,m in enumerate(mix)])+label(300,500,'#fff','630','PÁGINAS','300 folhas em 3 níveis · 144 cartões de comunicação<br>15 histórias · 24 tarefas · PEI e relatório','rubik-mono-one','#6a11cb',bs=190,ms=70,x=90,bd='#6a11cb',ss=30)+foot('#6a11cb','#fff','#ffde00','#2b0b57','lilita-one')); NOL(30)
run=run.replace("{12:logo('left:455px','top:660px'),20:logo('right:28px','top:890px')}.get(i,logo())","LG.get(i,logo())")
exec("from playwright.sync_api"+run)
