import wave,numpy as np,subprocess
SR=48000
def rd(p):
    o=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout;return np.frombuffer(o,np.float32).copy()
g=np.random.default_rng(4)
def pop(f=520):t=np.arange(int(.12*SR))/SR;return np.sin(2*np.pi*(f*t+700*t*t))*np.exp(-t*34)*.5
def paper():
    t=np.arange(int(.22*SR))/SR;n=g.standard_normal(len(t));n=np.diff(n,prepend=0);return n*np.exp(-((t-.05)/.05)**2)*.16
def tick():t=np.arange(int(.05*SR))/SR;return np.sin(2*np.pi*1500*t)*np.exp(-t*120)*.35
def whoosh(d=.5):
    t=np.arange(int(d*SR))/SR;n=np.convolve(g.standard_normal(len(t)),np.ones(24)/24,'same');return n*np.sin(np.pi*t/d)**2*.55
def mk(k,dur,voc,mus,mt,ev,mv):
    n=int(dur*SR);V=np.zeros(n);X=np.zeros(n)
    def add(b,t,s,a=1):
        i=int(t*SR);m=min(n,i+len(s))
        if m>i:b[i:m]+=s[:m-i]*a
    for t,s in voc:add(V,t,s)
    M=np.zeros(n);add(M,mt,mus);env=np.convolve(np.abs(V),np.ones(9600)/9600,'same');M*=mv*(1-.55*np.clip(env/.05,0,1))
    for t,s in ev:add(X,t,s,.6)
    o=V+M+X;o=np.clip(o/max(1,abs(o).max()*1.02),-1,1);w=wave.open(f'voz/mix{k}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype('<i2').tobytes());w.close()
v=rd('voz/v1.wav')
mk(1,58.6,[(0,v)],rd('voz/m1.wav'),0,[(4.6,whoosh(1.6)),(7.9,whoosh(1.)),(11.5,whoosh(.6)),(14.4,pop(700)),(28.35,pop(700)),(15,pop(900))]+[(30.95+i*.09,paper()) for i in range(12)]+[(33.75,paper()),(34.7,paper()),(35.6,paper())]+[(37.45+i*.22,paper()) for i in range(4)]+[(43,pop(800)),(44.4,paper()),(45.2,paper()),(47.4,pop()),(49,pop()),(55.1,whoosh(.6)),(55.5,pop(900))],.17)
v=rd('voz/v2.wav');c=lambda a,b:v[int(a*SR):int(b*SR)]
mk(2,67.3,[(0,c(0,6.9)),(8.5,c(6.9,8.95)),(12.15,c(8.95,11.2)),(15.6,c(11.2,62.1))],rd('voz/m2.wav'),18.1,[(i+.3,tick()) for i in range(13)]+[(13.3,pop(900)),(20.1,whoosh(.6)),(29.0,paper()),(29.4,paper())]+[(31.9+i*.38,paper()*.7) for i in range(11)]+[(33.5,pop(900)),(39,whoosh(.8)),(42.1,pop(800)),(45.85,paper()),(46.45,paper()),(47.55,paper()),(48.65,paper()),(49.45,paper())]+[(52.1+i*.22,paper()) for i in range(4)]+[(56.8,pop(800)),(58.1,paper()),(58.5,paper())]+[(60.05+i*.12,pop(500+90*i)) for i in range(4)]+[(64.2,whoosh(.6)),(64.6,pop(900))],.17)
