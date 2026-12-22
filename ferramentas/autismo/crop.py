from PIL import Image,ImageDraw
import numpy as np
k=1406/644
def cut(im):
    w,h=im.size;m=im.convert('RGB').copy()
    for i in range(0,w,6):
        for y in (0,h-1):
            if sum(m.getpixel((i,y)))>735: ImageDraw.floodfill(m,(i,y),(255,0,255),thresh=30)
    for i in range(0,h,6):
        for x in (0,w-1):
            if sum(m.getpixel((x,i)))>735: ImageDraw.floodfill(m,(x,i),(255,0,255),thresh=30)
    a=np.array(m);mk=~((a[...,0]==255)&(a[...,1]==0)&(a[...,2]==255))
    o=Image.fromarray(np.dstack([np.array(im.convert('RGB')),(mk*255).astype('uint8')]),'RGBA');return o.crop(o.getbbox())
import subprocess
def pg(f,p): 
    subprocess.run(['pdftoppm','-r','340','-f',str(p),'-l',str(p),'-png','-singlefile',f'pdf/{f}.pdf','web/_t']);return Image.open('web/_t.png').convert('RGB')
def c(im,x0,y0,x1,y1): s=im.width/644;return im.crop((int(x0*s),int(y0*s),int(x1*s),int(y1*s)))
e=pg('emo',19)
for i in range(12): r,q=divmod(i,3);cx=134+188*q;y=112+179*r;cut(c(e,cx-62,y,cx+62,y+118)).save(f'web/f{i}.png')
n=0
for p in (24,25,26):
    r=pg('rot',p)
    for i in range(16): a,q=divmod(i,4);c(r,49+140*q,114+172*a,175+140*q,272+172*a).resize((252,316)).save(f'web/c{n}.png');n+=1
    if p==24: cut(c(r,195,640,312,735)).save('web/bell.png')
t=pg('emo',5);cut(c(t,184,550,274,668)).save('web/ears.png')
cut(c(pg('gos',44),175,545,470,825)).save('web/rex.png')
