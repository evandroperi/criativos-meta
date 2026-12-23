from PIL import Image
import sys
a,b=int(sys.argv[1]),int(sys.argv[2]);S=Image.new('RGB',(5*400,((b-a)//5+1)*500))
for k,i in enumerate(range(a,b+1)): S.paste(Image.open(f'out/ARI{i:02d}.jpg').resize((400,500),3),(k%5*400,k//5*500))
S.save(sys.argv[3],quality=92)
