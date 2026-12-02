import sys; sys.path.insert(0,'/home/claude/dl')
from helper import *
im=render('pdf/14.pdf',12); d=ImageDraw.Draw(im,'RGBA')
cols=[84,191,298,404,511]
for row,(t,b) in enumerate([(282,402),(423,543)]):
    for i,cx in enumerate(cols):
        x0,x1=(cx-44)*S,(cx+44)*S; y0,y1=t*S,b*S
        if row==0 and i==3:
            d.ellipse([x0-30,y0-30,x1+30,y1+30],outline=(0,160,80,255),width=12)
        else:
            d.line([(x0,y0),(x1,y1)],fill=(220,30,50,170),width=9); d.line([(x1,y0),(x0,y1)],fill=(220,30,50,170),width=9)
put(d,175,778,"Tom!",30)
im.save('solved/detetive.png')
