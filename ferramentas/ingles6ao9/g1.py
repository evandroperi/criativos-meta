from base import *

def c01():  # branco tipográfico, 593 gigante (modelo EJA01)
    im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
    mtext(d,(W/2,120),NAME,f(76),C['navy'])
    mtext(d,(W/2,345),'593',anton(330),C['blue'])
    mtext(d,(W/2,545),'páginas de Inglês para o Fundamental II',nun(44,900),'#222')
    y=620
    for i,(a,p,c) in enumerate(YEARS):
        x=70+(i%2)*480; yy=y+(i//2)*128
        d.rounded_rectangle([x,yy,x+460,yy+108],radius=26,fill=c)
        mtext(d,(x+230,yy+36),'CADERNO DO '+a,f(40),'white'); mtext(d,(x+230,yy+80),p,nun(32,800),'white')
    y=900
    for t in ['8 unidades por ano, todas segundo a BNCC','Listening com roteiro · Mapas mentais de gramática','Speaking, Writing, Cultura, Teste e Atividade adaptada']:
        mtext(d,(W/2,y),t,nun(34,800),'#333'); y+=52
    d.rectangle([0,1075,W,H],fill=C['grn'])
    mtext(d,(W/2,1135),'EDITÁVEL · GABARITO COM BNCC · PDF',f(48),'white')
    pill(d,W/2,1190,'VER DETALHES',f(40),C['yel'],C['navy'],padx=52,h=68)
    save(im,1)

def c02():  # amarelo: material de adolescente (modelo EJA02)
    im=Image.new('RGB',(W,H),C['yel']); d=ImageDraw.Draw(im)
    ctext(d,70,'Material de ADOLESCENTE',anton(92),C['navy'],maxw=1000)
    ctext(d,180,'para aluno adolescente.',anton(92),C['pur'],maxw=1000)
    for i in range(4):
        c=card(cover(i),(230,330),[-4,2,-2,4][i],border=6,shadow=110)
        put(im,c,155+i*257,470)
    d=ImageDraw.Draw(im)
    for i,(a,p,col) in enumerate(YEARS): pill(d,155+i*257,640,a,f(32),col,'white',padx=22,h=50)
    put(im,card(sheet(48),(330,470),-3,shadow=120),330,960)
    put(im,card(sheet(52),(330,470),3,shadow=120),750,960)
    d=ImageDraw.Draw(im); d.rectangle([0,H-170,W,H],fill=C['navy'])
    mtext(d,(W/2,H-130),NAME+' · BNCC',f(54),'white')
    pill(d,W/2,H-92,'VER DETALHES',f(36),C['lime'],C['navy'],padx=46,h=58)
    save(im,2)

def c03():  # azul-marinho: sem folhinha infantil (modelo EJA03)
    im=Image.new('RGB',(W,H),C['navy']); d=ImageDraw.Draw(im)
    ctext(d,70,'Seu aluno tem 13 anos.',anton(88),'white')
    ctext(d,180,'A folha dele não pode ter patinho.',f(54),C['lime'],maxw=980)
    put(im,card(sheet(50),(560,800),-2,shadow=160),340,690)
    d=ImageDraw.Draw(im)
    y=330
    for t in ['Fake news','Propaganda','Vida online','Meio ambiente','Debate']:
        pill(d,850,y+80,t,f(38),C['pink'] if y%2 else C['cyan'],'white' if y%2 else C['navy'],padx=28,h=64); y+=92
    namebar(im,h=210,bg=C['lime'],fg=C['navy'],subc=C['navy'],ctabg=C['navy'])
    save(im,3)

def chalkboard():
    im=Image.new('RGB',(W,H),(38,62,52)); im=noise(im,40,7)
    d=ImageDraw.Draw(im); d.rectangle([0,0,W-1,H-1],outline=(120,84,48),width=28)
    return im
def c04():  # quadro-negro: listening sem áudio
    im=chalkboard(); d=ImageDraw.Draw(im); ch=(245,245,235)
    ctext(d,70,'LISTENING',mark(110),ch)
    ctext(d,210,'SEM ÁUDIO?',mark(110),C['yel'])
    ctext(d,360,'Sim! O roteiro vem pronto para você ler em voz alta. Funciona sem internet e sem caixa de som.',gochi(48),ch,maxw=900)
    b=img('bonus-ingles-6-ao-9-ano.jpg').crop((20,40,1180,440))
    put(im,card(b,(940,330),-1,border=8,shadow=150),W/2,780)
    d=ImageDraw.Draw(im)
    ctext(d,965,'+ mapa mental de gramática em cada unidade',gochi(46),C['lime'],maxw=940)
    namebar(im,h=210,bg=(245,240,225),fg=(38,62,52),subc='#555',ctabg=C['ora'])
    save(im,4)

def c05():  # folha respondida na mesa + post-it (modelo EJA11)
    im=wood(); s=filled14().crop((30,20,870,1110))
    put(im,card(s,(900,1160),-2,shadow=150),470,600)
    st=sticky('Atividade de verdade do 6º ano',(280,240),ang=7,fs=54); im.paste(st,(760,120),st)
    st2=sticky('593 páginas + gabarito',(270,200),col=(170,225,255),ang=-6,fs=52); im.paste(st2,(770,470),st2)
    d=ImageDraw.Draw(im); d.rectangle([0,H-160,W,H],fill=(18,22,64))
    mtext(d,(W/2,H-118),NAME,f(58),'white'); pill(d,W/2,H-82,'VER TODAS AS PÁGINAS',f(36),C['yel'],C['navy'],padx=46,h=60)
    save(im,5)

def kid_sheet():
    p=Image.open('/home/claude/ii_ads/src/p/05.jpg').convert('RGB'); return p.crop((97,227,983,1508))
def c06():  # nós x eles (modelo EJA13)
    im=Image.new('RGB',(W,H),(245,245,250)); d=ImageDraw.Draw(im)
    ctext(d,50,'Para uma turma de 8º ano,',f(62),C['navy'])
    ctext(d,122,'qual folha você entregaria?',f(62),C['pur'])
    a=card(kid_sheet(),(440,630),-3,shadow=110); b=card(sheet(35),(440,630),3,shadow=110)
    put(im,a,280,560); put(im,b,800,560)
    d=ImageDraw.Draw(im)
    d.line([(100,290),(460,840)],fill=C['red'],width=18); d.line([(460,290),(100,840)],fill=C['red'],width=18)
    circle(d,800,560,265,345,C['grn'],12)
    pill(d,280,900,'folhinha infantil',f(36),'#999','white',padx=30,h=58)
    pill(d,800,900,'Will × Might · 8º ano',f(36),C['grn'],'white',padx=30,h=58)
    ctext(d,990,'Conteúdo da idade dele: futuro, previsões, debate, notícias.',nun(36,800),'#333',maxw=960)
    namebar(im,h=220,bg=C['navy'],fg='white',subc='#C9D2FF',ctabg=C['lime'],ctaf=C['navy'])
    save(im,6)

def c07():  # barra de busca (modelo EJA14)
    im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
    d.rounded_rectangle([50,100,1030,210],radius=55,fill='white',outline=(220,220,220),width=3)
    d.ellipse([85,130,130,175],outline=(120,120,120),width=6); d.line([(124,170),(145,192)],fill=(120,120,120),width=7)
    d.text((170,132),'inglês 6º ao 9º ano BNCC com gabarito',font=lf(38,False),fill=(40,40,40))
    d.line([(50,260),(1030,260)],fill=(235,235,235),width=2)
    d.text((70,290),'atividadesanosiniciais.com.br',font=lf(28,False),fill=(32,33,36))
    d.text((70,330),'Inglês 6º ao 9º Ano – BNCC',font=lf(54),fill=(26,13,171))
    y=405
    for t in ['4 cadernos completos com 593 páginas: vocabulário, leitura, gramática com mapas mentais, listening com roteiro, speaking, writing, teste e atividade adaptada.','PDF pronto para imprimir + PowerPoint editável. Gabarito com códigos e habilidades da BNCC.']:
        for ln in wrap(d,t,lf(32,False),940): d.text((70,y),ln,font=lf(32,False),fill=(77,81,86)); y+=44
        y+=8
    for i,n in enumerate([4,24,41,60]):
        put(im,card(sheet(n),(225,320),0,shadow=90),175+i*245,y+190)
    y+=380; d=ImageDraw.Draw(im)
    for i,(a,p,c) in enumerate(YEARS):
        pill(d,175+i*245,y,a,f(32),c,'white',padx=24,h=50)
    namebar(im,h=210,bg=C['blue'],fg='white',subc='#DDE4FF',ctabg=C['yel'],ctaf=C['navy'])
    save(im,7)

def c08():  # app de notas (modelo EJA15)
    im=Image.new('RGB',(W,H),(250,249,246)); d=ImageDraw.Draw(im)
    d.text((40,40),'< Notas',font=lf(40,False),fill=(224,166,0))
    d.text((60,120),'Planejamento de Inglês',font=lf(68),fill=(20,20,20))
    d.text((60,205),'6º, 7º, 8º e 9º ano',font=lf(40,False),fill=(120,120,120))
    y=275
    for t in ['Unidades prontas segundo a BNCC','Listening com roteiro para ler','Gramática em mapa mental','Speaking e Writing em etapas','Teste de 10 pontos por unidade','Atividade adaptada (inclusão)','Gabarito com códigos BNCC']:
        d.ellipse([60,y+4,108,y+52],fill=(224,166,0)); d.line([(72,y+29),(82,y+40),(98,y+16)],fill='white',width=6)
        d.text((130,y+4),t,font=lf(40,False),fill=(40,40,40)); y+=70
    for i,n in enumerate([16,28,54]): put(im,card(sheet(n),(270,386),0,shadow=80),220+i*320,y+205)
    d=ImageDraw.Draw(im); d.rectangle([0,H-160,W,H],fill=C['pur'])
    mtext(d,(W/2,H-118),'Achei: '+NAME,f(56),'white'); pill(d,W/2,H-82,'VER DETALHES',f(36),C['yel'],C['navy'],padx=46,h=60)
    save(im,8)

def c09():  # placa de trânsito (modelo EJA17)
    im=vgrad((120,190,240),(210,235,250)); d=ImageDraw.Draw(im)
    d.rectangle([0,1040,W,H],fill=(70,70,75))
    for x in (200,880): d.rectangle([x-35,620,x+35,1080],fill=(130,130,135))
    d.rounded_rectangle([60,90,1020,760],radius=34,fill=(0,122,61),outline='white',width=10)
    ctext(d,115,'INGLÊS',anton(110),'white'); ctext(d,240,'6º AO 9º ANO',anton(80),C['yel'])
    d.line([(110,360),(970,360)],fill='white',width=5)
    y=385
    for (a,p,c),arr in zip(YEARS,['u','r','l','u']):
        x0,cy=130,y+38
        if arr=='u': d.polygon([(x0+30,cy-30),(x0+60,cy+5),(x0+42,cy+5),(x0+42,cy+32),(x0+18,cy+32),(x0+18,cy+5),(x0,cy+5)],fill='white')
        if arr=='r': d.polygon([(x0,cy-12),(x0+32,cy-12),(x0+32,cy-30),(x0+62,cy),(x0+32,cy+30),(x0+32,cy+12),(x0,cy+12)],fill='white')
        if arr=='l': d.polygon([(x0+62,cy-12),(x0+30,cy-12),(x0+30,cy-30),(x0,cy),(x0+30,cy+30),(x0+30,cy+12),(x0+62,cy+12)],fill='white')
        d.text((220,y),'Caderno do '+a,font=lf(54),fill='white')
        w=d.textlength(p,font=lf(40,False)); d.text((960-w,y+10),p,font=lf(40,False),fill='white'); y+=88
    d.rounded_rectangle([230,800,850,920],radius=20,fill='white',outline=(0,122,61),width=8)
    mtext(d,(540,860),'593 PÁGINAS · BNCC',f(64),(0,122,61))
    d.rectangle([0,1070,W,1080],fill='white')
    ctext(d,1110,'O caminho completo do Fundamental II',f(44),'white')
    cta(im,H-115,C['yel'],C['navy'])
    save(im,9)

def cork():
    random.seed(19); im=Image.new('RGB',(W,H),(190,145,95)); d=ImageDraw.Draw(im)
    for _ in range(9000):
        x,y=random.randint(0,W),random.randint(0,H); v=random.randint(-35,25); r=random.randint(1,3)
        d.ellipse([x,y,x+r,y+r],fill=(190+v,145+v,95+v))
    return im
def polaroid(n,cap,ang,crop=(0,60,893,700)):
    p=sheet(n).crop(crop); p.thumbnail((300,240)); pl=Image.new('RGB',(330,320),'white'); pl.paste(p,((330-p.width)//2,15))
    dd=ImageDraw.Draw(pl); dd.text(((330-dd.textlength(cap,font=hand(46)))/2,258),cap,font=hand(46),fill=(40,40,40))
    return card(pl,(330,320),ang,shadow=130)
def c10():  # mural de cortiça (modelo EJA18)
    im=cork(); d=ImageDraw.Draw(im)
    st=sticky('Uma unidade tem 16 páginas:',(820,100),col=(255,255,255),ang=-2,fs=68); im.paste(st,(40,40),st)
    items=[(14,'vocabulary'),(41,'reading'),(9,'mapa mental'),(13,'adaptada'),(55,'rules & advice'),(45,'gabarito')]
    pos=[(190,330,-6),(190,680,5),(190,1010,-3),(890,330,6),(890,680,-5),(890,1010,4)]
    for (n,cap),(x,y,a) in zip(items,pos):
        put(im,polaroid(n,cap,a),x,y); d=ImageDraw.Draw(im); d.ellipse([x-12,y-150,x+12,y-126],fill=(220,40,40))
    put(im,card(sheet(28),(380,543),0),540,560)
    d=ImageDraw.Draw(im); d.ellipse([528,300,552,324],fill=(40,90,220))
    st=sticky('× 32 unidades',(300,110),col=(255,236,120),ang=3,fs=62); im.paste(st,(380,830),st)
    d.rectangle([0,H-150,W,H],fill=(25,25,30)); mtext(d,(W/2,H-110),NAME,f(56),'white'); cta(im,H-78,C['lime'],C['navy'],fs=36)
    save(im,10)

FN={1:c01,2:c02,3:c03,4:c04,5:c05,6:c06,7:c07,8:c08,9:c09,10:c10}
if __name__=='__main__':
    sel=[int(a) for a in sys.argv[1:]] or list(FN)
    for i in sel: FN[i]()
