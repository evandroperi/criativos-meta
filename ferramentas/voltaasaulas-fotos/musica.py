import numpy as np, wave
SR=44100; BPM=118; b=60/BPM; DUR=float(__import__('sys').argv[1])
n=int(SR*DUR); out=np.zeros(n)
def mid(m): return 440*2**((m-69)/12)
def add(t,sig):
    i=int(t*SR); j=min(n,i+len(sig)); 
    if i<n: out[i:j]+=sig[:j-i]
def pluck(f,d,v):
    t=np.arange(int(d*SR))/SR; env=np.exp(-t*6)*np.minimum(1,t*200)
    s=np.sin(2*np.pi*f*t)+0.5*np.sin(4*np.pi*f*t)+0.25*np.sin(6*np.pi*f*t)
    return v*s*env
def bass(f,d,v):
    t=np.arange(int(d*SR))/SR; env=np.exp(-t*3)*np.minimum(1,t*100)
    return v*np.tanh(2*np.sin(2*np.pi*f*t))*env
def kick():
    t=np.arange(int(.25*SR))/SR; f=50+90*np.exp(-t*30); return .9*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*12)
def hat():
    t=np.arange(int(.06*SR))/SR; r=np.random.default_rng(1).standard_normal(len(t)); r=np.diff(r,prepend=0); return .12*r*np.exp(-t*60)
def clap():
    t=np.arange(int(.15*SR))/SR; r=np.random.default_rng(2).standard_normal(len(t)); return .25*r*np.exp(-t*25)
prog=[(60,[60,64,67]),(55,[59,62,67]),(57,[60,64,69]),(53,[60,65,69])]  # C G Am F
mel=[[76,74,72,74],[74,71,74,79],[76,72,76,81],[77,76,72,69]]
bar=4*b; nb=int(DUR/bar)+1
for k in range(nb):
    t0=k*bar; root,ch=prog[k%4]
    for q in range(8):  # colcheias de acorde
        for m in ch: add(t0+q*b/2, pluck(mid(m),b*0.9,.07))
    for q in range(4):
        add(t0+q*b, bass(mid(root-24),b*0.95,.35))
        if k>=1: add(t0+q*b,kick())
        add(t0+q*b+b/2,hat())
        if q%2==1 and k>=2: add(t0+q*b,clap())
    if k>=2:
        for q,m in enumerate(mel[k%4]): add(t0+q*b, pluck(mid(m),b*1.2,.11))
fade=int(2*SR); out[-fade:]*=np.linspace(1,0,fade)
out=out/np.max(np.abs(out))*0.8
w=wave.open('musica.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
