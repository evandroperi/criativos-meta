from base import *

def c11():  # carta manuscrita (modelo EJA19)
    im=Image.new('RGB',(W,H),(252,250,240)); d=ImageDraw.Draw(im)
    for y in range(180,H-200,62): d.line([(0,y),(W,y)],fill=(190,215,240),width=2)
    d.line([(100,0),(100,H)],fill=(240,140,140),width=3)
    txt=['Prof.,','','seu aluno do 8º ano não quer','colorir o alfabeto.','Ele quer falar de série, de jogo,','de celular e de fake news.','Em inglês.','','Fizemos 593 páginas assim.']
    y=110
    for t in txt: d.text((140,y),t,font=hand(68),fill=C['ink']); y+=62
    put(im,card(sheet(52),(250,356),7),910,960)
    d.text((140,y+16),'— Atividades Anos Iniciais',font=hand(54),fill=(80,80,80))
    d.rectangle([0,H-180,W,H],fill=C['navy']); mtext(d,(W/2,H-138),NAME,f(58),'white')
    pill(d,W/2,H-100,'VER DETALHES',f(38),C['yel'],C['navy'],padx=50,h=64)
    save(im,11)

def c12():  # cupom (modelo EJA20)
    im=vgrad((60,60,90),(20,20,40)); d=ImageDraw.Draw(im)
    rc=Image.new('RGB',(640,1080),'white'); rd=ImageDraw.Draw(rc)
    mono=ImageFont.truetype(DJ+'DejaVuSansMono-Bold.ttf',30); mono2=ImageFont.truetype(DJ+'DejaVuSansMono.ttf',28)
    def rl(y,a,b='',fn=mono2):
        rd.text((30,y),a,font=fn,fill=(30,30,30))
        if b: rd.text((610-rd.textlength(b,font=fn),y),b,font=fn,fill=(30,30,30))
    rl(30,'  ATIVIDADES ANOS INICIAIS',fn=mono); rl(70,'  INGLES 6o AO 9o ANO - BNCC'); rl(110,'-'*36)
    y=150
    for a,b in [('CADERNO DO 6o ANO','152 pg'),('CADERNO DO 7o ANO','147 pg'),('CADERNO DO 8o ANO','148 pg'),('CADERNO DO 9o ANO','146 pg')]: rl(y,a,b); y+=48
    rl(y,'-'*36); y+=44; rl(y,'TOTAL','593 pg',fn=mono); y+=64
    for a in ['UNIDADES ............... 32','MAPAS MENTAIS .......... 32','LISTENING C/ ROTEIRO ... SIM','ATIVIDADE ADAPTADA ..... SIM','TESTE 10 PONTOS ........ SIM','GABARITO + BNCC ........ SIM','EDITAVEL (PPTX) ........ SIM','FOLHINHA INFANTIL ...... NAO']:
        rl(y,a); y+=46
    rl(y+10,'-'*36); rl(y+60,'  THANK YOU, TEACHER!',fn=mono)
    for x in range(0,640,20): rd.polygon([(x,1080),(x+10,1064),(x+20,1080)],fill=(35,35,60))
    put(im,card(rc,(640,1080),-3,shadow=170),W/2-150,600)
    put(im,card(sheet(37),(270,386),6),920,560)
    d=ImageDraw.Draw(im); d.rectangle([0,H-160,W,H],fill='white'); mtext(d,(W/2,H-118),NAME,f(58),C['navy'])
    pill(d,W/2,H-84,'VER DETALHES',f(36),C['pur'],'white',padx=46,h=60)
    save(im,12)

def c13():  # varal (modelo DE09)
    im=vgrad('#FFE3EE','#FFF6D6'); d=ImageDraw.Draw(im)
    mtext(d,(W/2,95),'Toda unidade tem:',f(70),C['navy'])
    items=[(14,'VOCABULARY',C['blue']),(41,'READING',C['grn']),(9,'GRAMMAR',C['pur']),(13,'ADAPTADA',C['pink']),(55,'SPEAKING',C['ora']),(60,'GABARITO',C['cyan'])]
    for row in range(2):
        y0=200+row*450; d.line([(0,y0+20),(W/2,y0+50),(W,y0+20)],fill=(90,70,60),width=5)
        for k in range(3):
            n,lab,col=items[row*3+k]; x=190+k*350; ang=[-4,3,-2][k]
            c=card(sheet(n),(240,342),ang,shadow=100); put(im,c,x,y0+230)
            d=ImageDraw.Draw(im); d.rounded_rectangle([x-12,y0+28,x+12,y0+92],radius=5,fill='#E9B44C')
            pill(d,x,y0+378,lab,f(32),col,'white',padx=22,h=50)
    namebar(im,h=210,bg=C['navy'],fg='white',subc='#C9D2FF',ctabg=C['pink'])
    save(im,13)

def c14():  # o que cada ano aprende (modelo EN09)
    im=Image.new('RGB',(W,H),'#F4F1FF'); d=ImageDraw.Draw(im)
    mtext(d,(470,80),'O que cada ano aprende',f(62),C['navy'])
    mtext(d,(470,140),'no Inglês 6º ao 9º Ano (BNCC)',nun(40,900),C['pur'])
    rows=[('6º','verb to be · have got · there is · present simple e continuous · can','família, escola, rotina, esportes'),
          ('7º','past simple e continuous · could · conectores','histórias de vida, invenções, lendas'),
          ('8º','going to · will · comparativos · quantifiers','planos, recordes, comida, notícias'),
          ('9º','condicionais · modais · voz passiva','propaganda, fake news, meio ambiente')]
    y=195
    for i,(a,g,t) in enumerate(rows):
        col=YEARS[i][2]
        d.rounded_rectangle([50,y,1030,y+215],radius=30,fill='white',outline=col,width=5)
        d.rounded_rectangle([50,y,250,y+215],radius=30,fill=col); d.rectangle([220,y,250,y+215],fill=col)
        mtext(d,(150,y+90),a,anton(96),'white'); mtext(d,(150,y+175),'ANO',f(40),'white')
        yy=y+28
        for ln in wrap(d,g,nun(34,900),740): d.text((280,yy),ln,font=nun(34,900),fill='#222'); yy+=44
        for ln in wrap(d,t,nun(32,700),740): d.text((280,yy+6),ln,font=nun(32,700),fill='#666'); yy+=42
        y+=232
    namebar(im,h=200,bg=C['pur'],fg='white',subc='#E7DBFF',ctabg=C['yel'],ctaf=C['navy'],sub='593 páginas · Gabarito com BNCC · Editável')
    save(im,14)

def c15():  # 16 páginas por unidade
    im=Image.new('RGB',(W,H),C['navy']); d=ImageDraw.Draw(im)
    mtext(d,(270,250),'16',anton(330),C['lime'])
    ctext(d,140,'páginas em',f(58),'white',cx=740,maxw=520); ctext(d,210,'cada unidade.',f(58),'white',cx=740,maxw=520)
    ctext(d,295,'São 32 unidades do 6º ao 9º ano.',nun(36,800),'#C9D2FF',cx=760,maxw=520)
    tiles=['Warm-up','Vocabulary','Vocabulary 2','Reading','Comprehension','Grammar 1','Grammar 2','Listening','Speaking','Writing','Culture','Review','Test','Adaptada','Mapa mental','Listening Script']
    cols=[C['blue'],C['pink'],C['ora'],C['grn'],C['pur'],C['cyan'],C['yel'],C['red']]
    for i,t in enumerate(tiles):
        x=60+(i%4)*245; y=470+(i//4)*165
        col=cols[i%8]; fg='white' if col not in (C['yel'],C['cyan']) else C['navy']
        d.rounded_rectangle([x,y,x+225,y+145],radius=24,fill=col)
        mtext(d,(x+28,y+30),str(i+1),f(34),fg)
        for k,ln in enumerate(wrap(d,t,f(36),200)): mtext(d,(x+112,y+78+k*38-(18 if len(wrap(d,t,f(36),200))>1 else 0)),ln,f(36),fg)
    namebar(im,h=210,bg='white',fg=C['navy'],ctabg=C['pink'])
    save(im,15)

def c16():  # mapas mentais
    im=Image.new('RGB',(W,H),'#FFF4E0'); d=ImageDraw.Draw(im)
    mtext(d,(470,100),'32 mapas mentais',f(84),C['pur'])
    mtext(d,(W/2,185),'A gramática inteira cabe numa folha.',nun(42,900),'#333')
    put(im,card(sheet(24),(560,800),-2,shadow=140),W/2,665)
    d=ImageDraw.Draw(im)
    tags=[('verb to be',C['blue'],150,320,-8),('past simple',C['grn'],930,300,7),('will × might',C['ora'],140,1010,6),('conditionals',C['pink'],930,1000,-6),('modal verbs',C['cyan'],930,650,5),('comparatives',C['yel'],150,660,-5)]
    for t,col,x,y,a in tags:
        tg=Image.new('RGBA',(330,110),(0,0,0,0)); td=ImageDraw.Draw(tg)
        td.rounded_rectangle([5,5,325,105],radius=50,fill=col,outline='white',width=6)
        fg=C['navy'] if col in (C['yel'],C['cyan']) else 'white'
        mtext(td,(165,55),t,f(40),fg); tg=tg.rotate(a,expand=True,resample=Image.BICUBIC); put(im,tg,x,y)
    namebar(im,h=200,bg=C['pur'],fg='white',subc='#E7DBFF',ctabg=C['yel'],ctaf=C['navy'])
    save(im,16)

def c17():  # atividade adaptada
    im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
    ctext(d,55,'Nenhum aluno fica',f(66),C['navy'],cx=470); ctext(d,130,'para trás.',f(66),C['navy'],cx=470)
    ctext(d,215,'Toda unidade tem a versão adaptada (inclusão).',nun(38,900),C['pink'])
    put(im,card(sheet(25),(450,640),-2,shadow=110),290,630); put(im,card(sheet(26),(450,640),2,shadow=110),790,630)
    d=ImageDraw.Draw(im)
    pill(d,290,960,'versão da turma',f(38),C['blue'],'white',padx=30,h=62)
    pill(d,790,960,'versão adaptada',f(38),C['pink'],'white',padx=30,h=62)
    mtext(d,(540,630),'→',anton(110),C['ora'])
    ctext(d,1050,'mesmo conteúdo, com imagens e alternativas',nun(34,800),'#444')
    namebar(im,h=200,bg=C['navy'],fg='white',subc='#C9D2FF',ctabg=C['pink'])
    save(im,17)

def clip(s):
    cb=Image.new('RGBA',(s.width+80,s.height+150),(0,0,0,0)); d=ImageDraw.Draw(cb)
    d.rounded_rectangle([0,40,cb.width-1,cb.height-1],radius=30,fill=(150,100,55))
    cb.paste(s,(40,110)); d.rounded_rectangle([cb.width/2-130,0,cb.width/2+130,100],radius=22,fill=(170,170,180),outline=(110,110,120),width=5)
    return cb
def c18():  # gabarito na prancheta
    im=Image.new('RGB',(W,H),'#DFF5EA'); d=ImageDraw.Draw(im)
    s=sheet(45).copy(); sd=ImageDraw.Draw(s)
    for i,y in enumerate([215,330,450,560,680,790]): check(sd,800,y,48,C['red'],9)
    cb=clip(s); cb.thumbnail((560,880)); c=card(cb.convert('RGB'),(560,880),-3,shadow=140); put(im,c,330,640)
    d=ImageDraw.Draw(im)
    ctext(d,170,'Corrija',anton(100),C['grn'],cx=830,maxw=400)
    ctext(d,300,'em minutos.',anton(66),C['navy'],cx=830,maxw=400)
    y=440
    for t in ['Todas as respostas','Código da BNCC','Habilidade completa','Objeto de conhecimento']:
        d.ellipse([660,y+6,700,y+46],fill=C['grn']); d.line([(670,y+26),(678,y+36),(692,y+16)],fill='white',width=5)
        for k,ln in enumerate(wrap(d,t,nun(34,900),320)): d.text((715,y+k*40),ln,font=nun(34,900),fill='#222')
        y+=110
    namebar(im,h=200,bg=C['grn'],fg='white',subc='#E9FFF3',ctabg=C['navy'])
    save(im,18)

def c19():  # playlist (app de música genérico)
    im=vgrad('#3B1F8C','#0E0E14'); d=ImageDraw.Draw(im)
    cv=capa().resize((380,380),Image.LANCZOS); im.paste(cv,(70,90))
    d.text((480,120),'PLAYLIST DO PROFESSOR',font=lf(30),fill=(200,200,210))
    for k,ln in enumerate(['Inglês','6º ao 9º Ano'] ): d.text((478,165+k*92),ln,font=lf(84),fill='white')
    d.text((480,375),'32 unidades · 593 páginas',font=lf(34,False),fill=(200,200,210))
    d.ellipse([70,500,170,600],fill='#1ED760'); d.polygon([(108,525),(108,575),(148,550)],fill='black')
    d.text((200,525),'Listening com roteiro incluso',font=lf(38),fill='white')
    tracks=[('Hello, it\'s me','6º ano'),('Childhood Memories','7º ano'),('The World of Tomorrow','8º ano'),('Fact or Opinion?','9º ano'),('Daily Routine','6º ano'),('Inventions','7º ano'),('If We Change, the Planet Changes','9º ano')]
    y=640
    for i,(t,a) in enumerate(tracks):
        d.text((70,y),str(i+1),font=lf(36,False),fill=(170,170,180)); d.text((130,y-6),t,font=lf(40),fill='white'); d.text((130,y+42),a+' · unidade completa',font=lf(28,False),fill=(170,170,180))
        y+=72
    d=ImageDraw.Draw(im); d.rectangle([0,H-165,W,H],fill='white'); mtext(d,(W/2,H-122),NAME,f(58),C['navy'])
    pill(d,W/2,H-88,'VER DETALHES',f(36),'#1ED760','#0E0E14',padx=46,h=60)
    save(im,19)

def c20():  # game: level 6 → 9
    im=Image.new('RGB',(W,H),'#0B0F2E'); d=ImageDraw.Draw(im)
    for x in range(0,W,60): d.line([(x,0),(x,H)],fill='#141A45',width=2)
    for y in range(0,H,60): d.line([(0,y),(W,y)],fill='#141A45',width=2)
    mtext(d,(470,110),'LEVEL 6 → 9',anton(110),C['lime'])
    mtext(d,(W/2,205),'4 fases para zerar o Inglês do Fundamental II',nun(36,900),'white')
    y=270
    for i,(a,p,col) in enumerate(YEARS):
        d.rounded_rectangle([60,y,1020,y+175],radius=26,fill='#151B4D',outline=col,width=5)
        cv=cover(i); cv.thumbnail((110,150)); im.paste(cv,(90,y+14))
        d.text((230,y+18),'FASE %d · %s'%(i+1,a),font=f(46),fill=col)
        d.text((230,y+76),p+' · 8 unidades',font=nun(32,800),fill='white')
        d.rounded_rectangle([230,y+126,980,y+150],radius=12,fill='#2A3170'); d.rounded_rectangle([230,y+126,980,y+150],radius=12,fill=col)
        d.text((870,y+76),'100%',font=f(36),fill=col)
        y+=195
    mtext(d,(W/2,1080),'+ teste de 10 pontos ao fim de cada unidade',nun(34,900),C['cyan'])
    d.rectangle([0,H-170,W,H],fill=C['lime']); mtext(d,(W/2,H-128),NAME,f(58),'#0B0F2E')
    pill(d,W/2,H-92,'VER DETALHES',f(36),'#0B0F2E','white',padx=46,h=60)
    save(im,20)

FN={11:c11,12:c12,13:c13,14:c14,15:c15,16:c16,17:c17,18:c18,19:c19,20:c20}
if __name__=='__main__':
    sel=[int(a) for a in sys.argv[1:]] or list(FN)
    for i in sel: FN[i]()
