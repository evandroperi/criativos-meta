exec(open('/home/claude/aut/crop.py').read().split("e=pg('emo',19)")[0])
import glob
import cv2
def lim(im):
    a=np.array(im);n,l,st,_=cv2.connectedComponentsWithStats((a[...,3]>0).astype('uint8'),connectivity=8);H,W=a.shape[:2]
    for i in range(1,n):
        x,y,w,h,A=st[i]
        if (y<=2 or y+h>=H-9 or x<=1 or x+w>=W-1) and A<700 and h<16: a[l==i]=0
    o=Image.fromarray(a);return o.crop(o.getbbox())
def pg(f,p):
    subprocess.run(['pdftoppm','-r','200','-f',str(p),'-l',str(p),'-png','-singlefile',f'pdf/{f}.pdf','web/_t']);return Image.open('web/_t.png').convert('RGB')
n=0
for p in range(0):
    if (p-4)%3==2: continue
    im=pg('his',p)
    for y in (119,361,602): cut(c(im,96,y,297,y+224)).save(f'web/h{n}.png'); n+=1
print('cenas',n); n=0
for p in range(14,24):
    im=pg('rot',p)
    for y in (123,358,594):
        for x0,x1 in ((106,310),(388,592)): lim(cut(c(im,x0,y,x1,y+174))).save(f'web/p{n}.png'); n+=1
print('passos',n)
e=pg('emo',20)
for i in range(12): r,q=divmod(i,3);cx=134+188*q;y=106+179*r;lim(cut(c(e,cx-80,y+2,cx+80,y+124))).save(f'web/k{i}.png')
