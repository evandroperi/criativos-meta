import cv2,numpy as np
# folha 70 com a torre desenhada pela grade da própria folha (homografia grade normal -> grade esticada)
g=cv2.imread('vp/g70.png');S=300/140
src=np.float32([[139,959],[587.5,959],[587.5,1351.5],[139,1351.5]]);dst=np.float32([[129,465],[1029,465],[850,1475],[225,1475]])
M=cv2.getPerspectiveTransform(src,dst)
def P(l):return cv2.perspectiveTransform(np.float32([l]),M)[0]*S
top2=[(189,996),(314,967),(371,1038),(238,1073)];fr2=[(189,996),(238,1073),(243,1181),(196,1101)];rt2=[(238,1073),(371,1038),(366,1146),(243,1181)]
top1=[(153,1156),(196,1101),(243,1181),(366,1146),(369,1088),(393,1094),(327,1206)];fr1=[(153,1156),(327,1206),(324,1334),(166,1283)];rt1=[(327,1206),(393,1094),(384,1220),(324,1334)]
sh=[(389,1141),(430,1152),(526,1125),(584,1190),(491,1225),(467,1280),(324,1334),(384,1220)]
rng=np.random.default_rng(5);h,w=g.shape[:2]
def hatch(ang,k):
    n=rng.normal(0,1,(h,w)).astype(np.float32);K=np.zeros((41,41),np.float32);a=np.radians(ang);cv2.line(K,(int(20-19*np.cos(a)),int(20-19*np.sin(a))),(int(20+19*np.cos(a)),int(20+19*np.sin(a))),1,1);K/=K.sum();n=cv2.filter2D(n,-1,K);return n/n.std()*k
o=g.astype(np.float32)
def fill(l,c,ang,k,al):
    m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[np.round(P(l)).astype(np.int32)],255,cv2.LINE_AA);m=cv2.GaussianBlur(m,(0,0),1.2)[...,None]/255.*al
    t=np.clip(c+hatch(ang,k),0,255)[...,None];o[:]=o*(1-m)+t*m
fill(sh,150,20,9,.93);fill(top1,247,0,2,.95);fill(fr1,196,75,8,.97);fill(rt1,92,60,11,.97);fill(top2,249,0,2,.97);fill(fr2,188,80,8,.97);fill(rt2,206,100,7,.97)
o=np.clip(o,0,255).astype(np.uint8)
for l in(top1,fr1,rt1,top2,fr2,rt2):cv2.polylines(o,[np.round(P(l)).astype(np.int32)],True,(45,45,45),5,cv2.LINE_AA)
cv2.imwrite('vp/torre.png',o)
