from PIL import Image, ImageDraw, ImageFont
import os
O = "/home/claude/pac/out"; F = "/home/claude/fonts/Nunito.ttf"
def ui(s, w="Regular"):
    f = ImageFont.truetype(F, s)
    try: f.set_variation_by_name(w)
    except Exception: pass
    return f
INK=(20,20,22); GRAY=(120,120,128); BLUE=(0,149,246)
PW, PH = 540, 960  # tela de celular

def phone(screen):
    fr = Image.new("RGBA", (PW+36, PH+36), (0,0,0,0)); d = ImageDraw.Draw(fr)
    d.rounded_rectangle([0,0,PW+35,PH+35], 60, fill=(28,28,30))
    m = Image.new("L", screen.size, 0); ImageDraw.Draw(m).rounded_rectangle([0,0,PW-1,PH-1], 46, fill=255)
    sc = screen.convert("RGBA"); sc.putalpha(m); fr.alpha_composite(sc, (18,18)); return fr

def avatar(sz):
    a = Image.open(O + "/FM1_quadrado_1x1.png").crop((54,44,154,144)).resize((sz,sz))
    m = Image.new("L",(sz,sz),0); ImageDraw.Draw(m).ellipse([0,0,sz-1,sz-1],fill=255); a.putalpha(m); return a

def feed():
    s = Image.new("RGBA",(PW,PH),(255,255,255,255)); d = ImageDraw.Draw(s)
    d.text((20,40),"Instagram · Feed",font=ui(26,"ExtraBold"),fill=INK)
    y=80; s.alpha_composite(avatar(44),(16,y)); d.text((70,y+2),"atividadesanosiniciais",font=ui(20,"Bold"),fill=INK); d.text((70,y+24),"Patrocinado",font=ui(16),fill=GRAY)
    im = Image.open(O+"/FM1_feed_4x5.png").resize((PW, int(PW*1350/1080))); y+=60; s.paste(im,(0,y)); y+=im.height
    d.rectangle([0,y,PW,y+54],fill=(239,239,244)); d.text((16,y+27),"Ver detalhes",font=ui(20,"Bold"),fill=INK,anchor="lm"); d.text((PW-20,y+27),"›",font=ui(30,"Bold"),fill=INK,anchor="rm")
    y+=66
    for k in range(3): d.ellipse([16+k*50,y,46+k*50,y+30],outline=INK,width=3)
    y+=46
    d.text((16,y),"atividadesanosiniciais Professora, essa é a atividade…",font=ui(18),fill=INK)
    return phone(s)

def zones(s, top, bot, right=0):
    ov = Image.new("RGBA", s.size, (0,0,0,0)); d = ImageDraw.Draw(ov)
    d.rectangle([0,0,PW,top],fill=(255,0,0,45)); d.rectangle([0,PH-bot,PW,PH],fill=(255,0,0,45))
    if right: d.rectangle([PW-right,top,PW,PH-bot],fill=(255,0,0,45))
    s.alpha_composite(ov)

def stories():
    s = Image.open(O+"/FM1_stories_9x16.png").convert("RGBA").resize((PW,PH))
    zones(s, int(PH*0.13), int(PH*0.13)); d = ImageDraw.Draw(s)
    for i in range(3): d.rounded_rectangle([14+i*172,22,14+i*172+164,27],3,fill=(255,255,255,230) if i==0 else (255,255,255,110))
    s.alpha_composite(avatar(40),(16,42)); d.text((66,52),"atividadesanosiniciais  Patrocinado",font=ui(18,"Bold"),fill=INK)
    d.rounded_rectangle([PW//2-110,PH-92,PW//2+110,PH-46],23,fill=(255,255,255,240)); d.text((PW//2,PH-69),"Ver detalhes",font=ui(20,"Bold"),fill=INK,anchor="mm")
    d.line([(PW//2-12,PH-106),(PW//2,PH-118),(PW//2+12,PH-106)],fill=INK,width=4)
    return phone(s)

def reels():
    s = Image.open(O+"/FM1_reels_9x16.png").convert("RGBA").resize((PW,PH))
    zones(s, int(PH*0.14), int(PH*0.35), 70); d = ImageDraw.Draw(s)
    d.text((20,40),"Reels",font=ui(26,"ExtraBold"),fill=INK)
    for k,y in enumerate(range(PH-560, PH-260, 72)):
        d.ellipse([PW-52,y,PW-18,y+34],outline=INK,width=3)
    b = PH-int(PH*0.35)+40
    shade = Image.new("RGBA",(PW,PH-b),(0,0,0,120)); s.alpha_composite(shade,(0,b)); d = ImageDraw.Draw(s)
    s.alpha_composite(avatar(40),(16,b+20)); d.text((66,b+30),"atividadesanosiniciais · Patrocinado",font=ui(18,"Bold"),fill=(255,255,255))
    d.text((16,b+78),"Professora, essa é a atividade que mais pedem…",font=ui(18),fill=(255,255,255))
    d.rounded_rectangle([16,b+120,PW-80,b+170],10,fill=BLUE); d.text(((PW-64)//2,b+145),"Ver detalhes",font=ui(20,"Bold"),fill=(255,255,255),anchor="mm")
    return phone(s)

def coluna():
    W,H = 1000, 470; s = Image.new("RGBA",(W,H),(240,242,245,255)); d = ImageDraw.Draw(s)
    d.text((24,20),"Facebook no computador · coluna da direita",font=ui(26,"ExtraBold"),fill=INK)
    d.rounded_rectangle([24,70,640,H-24],12,fill=(255,255,255)); d.text((48,96),"(feed da pessoa)",font=ui(22),fill=GRAY)
    d.text((670,76),"Patrocinado",font=ui(22,"Bold"),fill=GRAY)
    sq = Image.open(O+"/FM1_quadrado_1x1.png").resize((150,150)); s.paste(sq,(670,112))
    d.text((834,118),"Da frase ao texto,",font=ui(20,"Bold"),fill=INK); d.text((834,144),"passo a passo",font=ui(20,"Bold"),fill=INK)
    d.text((834,176),"atividadesanosiniciais",font=ui(17),fill=GRAY); d.text((834,198),".com.br",font=ui(17),fill=GRAY)
    d.text((670,290),"Messenger / busca",font=ui(22,"Bold"),fill=GRAY)
    d.rounded_rectangle([670,322,976,420],12,fill=(255,255,255)); s.paste(Image.open(O+"/FM1_quadrado_1x1.png").resize((80,80)),(680,331))
    d.text((772,338),"Atividades Anos Iniciais",font=ui(17,"Bold"),fill=INK); d.text((772,362),"Patrocinado",font=ui(15),fill=GRAY); d.text((772,386),"Da frase ao texto…",font=ui(16),fill=INK)
    return s

f,st,r = feed(), stories(), reels()
W = f.width*3 + 80; sheet = Image.new("RGB",(W, f.height+60+470+90),(250,250,252)); x=20
for p in (f,st,r): sheet.paste(p,(x,20),p); x+=p.width+20
sheet.paste(coluna(),( (W-1000)//2, f.height+60))
ImageDraw.Draw(sheet).text((W//2, sheet.height-40),"Faixa vermelha = parte coberta pela interface do Instagram (nome, botão, legenda e ícones)",font=ui(24,"SemiBold"),fill=(200,40,40),anchor="mm")
sheet.save(O+"/FM1_mockups.jpg",quality=88); print("ok")
