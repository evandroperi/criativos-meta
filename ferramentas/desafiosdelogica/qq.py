import sys; sys.path.insert(0,'/home/claude/dl')
from helper import *
im=render('pdf/02.pdf',19); d=ImageDraw.Draw(im)
data={436:("Gabriel","gato","pão"),508:("Lucas","peixe","pizza"),580:("Rafael","cachorro","bolo"),651:("Júlia","cavalo","biscoito"),723:("Clara","porquinho","sorvete")}
for y,(n,b,l) in data.items():
    putl(d,238,y+3,n,17); putl(d,252,y+21,b,15); putl(d,244,y+39,l,15)
im.save('solved/quemequem.png')
