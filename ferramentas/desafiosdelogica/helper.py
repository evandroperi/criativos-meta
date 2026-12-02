import pdfplumber, subprocess, os
from PIL import Image, ImageDraw, ImageFont
DPI=200; S=DPI/72
HAND="/home/claude/fonts/GochiHand-Regular.ttf"
BLUE=(20,90,220)
def render(pdf,pageidx):
    out=f"/tmp/r_{os.path.basename(pdf)}_{pageidx}"
    subprocess.run(["pdftoppm","-r",str(DPI),"-png","-f",str(pageidx+1),"-l",str(pageidx+1),"-singlefile",pdf,out],check=True)
    return Image.open(out+".png").convert("RGB")
def words(pdf,pageidx):
    return pdfplumber.open(pdf).pages[pageidx].extract_words()
def hand(size): return ImageFont.truetype(HAND,int(size))
def put(d,x,y,txt,size,fill=BLUE):
    d.text((x*S,y*S),str(txt),font=hand(size*S),fill=fill,anchor="mm")
def putl(d,x,y,txt,size,fill=BLUE):
    d.text((x*S,y*S),str(txt),font=hand(size*S),fill=fill,anchor="lm")
