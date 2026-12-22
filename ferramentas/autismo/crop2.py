exec(open('/home/claude/aut/crop.py').read().split("e=pg('emo',19)")[0])
import glob
def pg(f,p):
    subprocess.run(['pdftoppm','-r','200','-f',str(p),'-l',str(p),'-png','-singlefile',f'pdf/{f}.pdf','web/_t']);return Image.open('web/_t.png').convert('RGB')
n=0
for p in range(4,48):
    if (p-4)%3==2: continue
    im=pg('his',p)
    for y in (119,361,602): cut(c(im,96,y,297,y+224)).save(f'web/h{n}.png'); n+=1
print('cenas',n); n=0
for p in range(14,24):
    im=pg('rot',p)
    for y in (123,358,594):
        for x0,x1 in ((106,310),(388,592)): cut(c(im,x0,y,x1,y+176)).save(f'web/p{n}.png'); n+=1
print('passos',n)
e=pg('emo',20)
for i in range(12): r,q=divmod(i,3);cx=134+188*q;y=106+179*r;cut(c(e,cx-83,y,cx+83,y+126)).save(f'web/k{i}.png')
n=0
for p in (4,12,20,28,36):
    im=pg('gos',p)
    for i in range(4): x=48+138.5*i; cut(c(im,x+5,123,x+126,223)).save(f'web/g{n}.png'); n+=1
S=Image.new('RGB',(1080,1155),'#6a11cb'); n=0
for a in range(1,6):
    subprocess.run(['pdftoppm','-r','30','-f','7','-l','66','-png',f'pdf/a{a}.pdf',f'web/t{a}'])
    for f in sorted(glob.glob(f'web/t{a}-*.png')): S.paste(Image.open(f).convert('RGB').resize((52,75),Image.LANCZOS),(n%20*54+1,n//20*77+1)); n+=1
S.save('web/w300.png'); print('folhas',n)
