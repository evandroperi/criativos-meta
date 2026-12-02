import sys
from PIL import Image
def sheet(cid,out):
    f=Image.open(f'out/{cid}_feed_4x5.png'); s=Image.open(f'out/{cid}_stories_9x16.png'); r=Image.open(f'out/{cid}_reels_9x16.png'); q=Image.open(f'out/{cid}_quadrado_1x1.png')
    h=900
    ims=[im.resize((int(im.width*h/im.height),h)) for im in (f,s,r)]+[q.resize((h,h))]
    W=sum(i.width for i in ims)+50*3+40
    sh=Image.new('RGB',(W,h+40),(40,40,48)); x=20
    for i in ims: sh.paste(i,(x,20)); x+=i.width+50
    sh.save(out,quality=85)
for c in sys.argv[1:]: sheet(c,f'out/mock_{c}.jpg')
