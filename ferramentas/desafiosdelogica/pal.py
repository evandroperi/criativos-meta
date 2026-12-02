import sys; sys.path.insert(0,'/home/claude/dl')
from helper import *
im=render('pdf/05.pdf',11); d=ImageDraw.Draw(im)
for y,t in zip([172,354,523,691],["4+5=9","7+2=9","6-5=1","4-0=4"]):
    put(d,488,y+34,t,25)
im.save('solved/palitos.png')
