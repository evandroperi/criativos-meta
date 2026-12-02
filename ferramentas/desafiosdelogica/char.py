import sys; sys.path.insert(0,'/home/claude/dl')
from helper import *
im=render('pdf/13.pdf',9); d=ImageDraw.Draw(im)
for y,t in zip([158,304,401,528,625,753],["2 quilos","13 figurinhas (8 + 5)","16 (soma 1, 2, 3, 4...)","5 anos (a mãe tem 35)","5 números: 7, 17, 27, 37, 47","91"]):
    putl(d,128,y+1,t,17)
im.save('solved/charadas.png')
