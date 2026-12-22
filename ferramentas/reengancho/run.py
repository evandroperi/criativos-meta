import sys; sys.path.insert(0,'/home/claude/rg')
from eng import *; from vids import V; import json
key=sys.argv[1]; mode=sys.argv[2]; v=V[key]; SP=1.06; SR=48000
O=R+'out/'+key+'/'; os.makedirs(O,exist_ok=True)
subprocess.run(['ffmpeg','-y','-v','error','-i',R+key+'.wav','-af',f'atempo={SP}','-ar',str(SR),'-ac','1',O+'v.wav'],check=True)
def rd(p): w=wave.open(p); return np.frombuffer(w.readframes(-1),np.int16).astype(np.float32)/32768
A=rd(O+'v.wav'); A24=rd(R+key+'.wav')
h=240; r=np.sqrt((A24[:len(A24)//h*h].reshape(-1,h)**2).mean(1)); on=r>0.012; S=[];i=0
while i<len(r):
    if on[i]:
        j=i
        while j<len(r) and on[j:j+18].any(): j+=1
        S.append((i/100,j/100)); i=j
    else: i+=1
Wd=json.load(open(R+key+'.json'))['words']
def quiet(t,w=.25):
    a=max(0,int((t-w)*100)); b=int((t+w)*100); s=np.convolve(r,np.ones(5)/5,'same'); return (a+int(np.argmin(s[a:b])))/100
SG=dict(enumerate(S))
if key=='eja':
    s,e=S[16]; c=quiet([x for x in Wd if x['text']=='São'][0]['start_ms']/1000); SG={i:(S[i] if i<16 else S[min(i,len(S)-1)]) for i in range(len(S))}; SG['16a']=(s,c); SG['16b']=(c,e)
if key=='art':
    s,e=S[0]; c=quiet([x for x in Wd if x['text'].startswith('desenho')][0]['end_ms']/1000); SG['0a']=(s,c); SG['0b']=(c,e)
def syl(t): return sum(ch in 'aeiouáéíóúâêôãõà' for ch in t.lower())+.6*len(t.split())
T=0; SH=[]; voice=[]; ev=[]; happy=None
for vis,lines,o in v['shots']:
    st=T; caps=[]
    if o.get('happy'): happy=T
    for q,(sid,txt) in enumerate(lines):
        a,b=SG[sid]; d=(b-a)/SP; voice.append((T,a/SP,b/SP))
        ch=[c.split('|') for c in txt.split('/')] if txt else []; w=[syl(c[-1]) for c in ch]; t=T
        for c,x in zip(ch,w): 
            L=d*x/sum(w); caps.append([t,t+L,c[0].replace('…','...')]); t+=L
        T+=d+(o.get('gap',.2) if q==len(lines)-1 else .16)
        if vis['k']=='end' and sid==max(k for k in SG if isinstance(k,int)): vis['bt']=voice[-1][0]-st
    T+=o.get('tail',0); 
    for i in range(len(caps)): caps[i][1]=caps[i+1][0] if i+1<len(caps) else T
    T=round(T*FPS)/FPS; vis['_d']=T-st; ev.append((vis['k'],st))
    fz=round(o.get('freeze',0)*FPS)/FPS
    if fz: ev.append(('freeze',T))
    SH.append((vis,st,T,caps,fz,o.get('hook'))); T+=fz
TOT=T; print(key,'dur',round(TOT,2),'shots',len(SH))
# --- som
def mix():
    n=int(TOT*SR)+SR//4; vo=np.zeros(n,np.float32)
    for t,a,b in voice:
        s=A[max(0,int((a-.03)*SR)):int((b+.07)*SR)].copy(); k=int(.008*SR); s[:k]*=np.linspace(0,1,k); s[-4*k:]*=np.linspace(1,0,4*k); i=max(0,int((t-.03)*SR)); m=min(n,i+len(s)); vo[i:m]+=s[:m-i]
    mu=np.zeros(n,np.float32); bt=60/92; g=np.random.default_rng(3)
    def add(b,t,s,a=1): 
        i=int(t*SR)
        if 0<=i<n: m=min(n,i+len(s)); b[i:m]+=s[:m-i]*a
    f=lambda m:440*2**((m-69)/12)
    def pad(ms,d):
        x=np.arange(int(d*SR))/SR; s=sum(np.sin(2*np.pi*f(m)*x*(1+k))+.4*np.sin(4*np.pi*f(m)*x) for m in ms for k in (-.002,.002)); return (s*np.minimum(1,np.minimum(x/.5,(d-x)/.5).clip(0))).astype(np.float32)/len(ms)
    def pl(m,d=.7): x=np.arange(int(d*SR))/SR; return ((np.sin(2*np.pi*f(m)*x)+.35*np.sin(4*np.pi*f(m)*x)+.12*np.sin(8*np.pi*f(m)*x))*np.exp(-x*6)*np.minimum(1,x*300)).astype(np.float32)
    mi=[(45,57,60,64),(41,53,57,60),(43,55,58,62),(40,52,56,59)]; ma=[(48,55,60,64),(43,55,59,62),(45,57,60,64),(41,53,57,60)]
    t=0;k=0
    while t<TOT:
        hp=happy is not None and t>=happy-.01; nx=t+4*bt
        if not hp and happy is not None and nx>happy: nx=happy
        c=(ma if hp else mi)[k%4]; d=nx-t
        if d>.05: add(mu,t,pad(c,d+.45),.16 if not hp else .15)
        q=0
        while t+q*bt/2<nx-.02: 
            add(mu,t+q*bt/2,pl(c[1:][[0,1,2,1][q%4]]+12*(1+(hp and q%8>3))),.13 if not hp else .2)
            if q%2==0: x=np.arange(int(.22*SR))/SR; add(mu,t+q*bt/2,(np.sin(2*np.pi*np.cumsum(46+60*np.exp(-x*35))/SR)*np.exp(-x*14)).astype(np.float32),.34 if (hp or q%4==0) else .16)
            q+=1
        t=nx;k+=1
    fx=np.zeros(n,np.float32)
    x=np.arange(int(1.5*SR))/SR; boom=(np.sin(2*np.pi*np.cumsum(38+70*np.exp(-x*9))/SR)*np.exp(-x*2.6)+.16*sum(np.sin(2*np.pi*f(m)*x) for m in (57,58,63,69))*np.exp(-x*1.7)*np.minimum(1,x*30)).astype(np.float32)
    nz=g.standard_normal(int(.34*SR)).astype(np.float32); nz=np.convolve(nz,np.ones(9)/9,'same'); y=np.linspace(0,1,len(nz)); wh=nz*np.sin(np.pi*y)**2
    pop=pl(84,.25)
    for (vis,st,en,_,fz,_h) in SH:
        if fz:
            add(fx,en,boom,.62); a=int(en*SR); b=int((en+fz)*SR); mu[a:b]*=.12
            for hb in (.55,.75): add(fx,en+hb,boom[:int(.25*SR)],.25)
        if vis['k']=='pag': 
            for j in range(len(vis['p'])): add(fx,st+j*vis['_d']/len(vis['p'])-.05,wh,.5)
        if vis['k'] in('num','end'): add(fx,st,pop,.35); add(fx,st+.07,pl(91,.3),.25)
    env=np.abs(vo); w=int(.06*SR); env=np.convolve(env[::48],np.ones(120)/120,'same'); env=np.repeat(env,48)[:n]; env=np.pad(env,(0,n-len(env))); duck=1/(1+env*7)
    fd=np.ones(n); fd[-int(.8*SR):]=np.linspace(1,0,int(.8*SR)); rms=np.sqrt((vo[np.abs(vo)>.01]**2).mean()); m=vo*(.16/rms)+mu*duck*fd*.42+fx*.42
    m=np.tanh(m*1.1); ww=wave.open(O+'m0.wav','wb'); ww.setnchannels(1); ww.setsampwidth(2); ww.setframerate(SR); ww.writeframes((m*32000).astype(np.int16).tobytes()); ww.close()
    subprocess.run(['ffmpeg','-y','-v','error','-i',O+'m0.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-ac','2',O+'m.wav'],check=True)
HC=hookcard(v['hook']); CC={}
def frame(sh,t):
    vis,st,en,caps,fz,hk=sh; tt=min(t,en-1/FPS)-st; d=en-st; T=min(t,en-1/FPS)
    fr={'img':lambda:draw_img(vis,min(1,tt/d),tt,T),'pag':lambda:draw_pages(vis,tt/d,tt,T,v['col']),'num':lambda:draw_num(vis,tt/d,tt,T,v['col']),'end':lambda:draw_end(vis,tt/d,tt,T,v['col'])}[vis['k']]()
    return fr
def over(fr,sh,t):
    vis,st,en,caps,fz,hk=sh
    if hk: s=ease(t/.3)*.25+.75 if t<.3 else 1; pastec(fr,HC,v.get('hx',W/2-30),v.get('hy',330),s)
    for a,b,c in caps:
        if a<=t<b and c:
            if c not in CC: CC[c]=caption(c)
            x=t-a; s=.72+.36*ease(x/.1) if x<.1 else 1.08-.08*ease((x-.1)/.12); pastec(fr,CC[c],W/2,vis.get('cy',1140 if vis['k']!='num' else 1180),s)
    paste(fr,LOGO,858,120) if not hk else paste(fr,LOGO,858,60)
def shotframe(sh,t,cache={}):
    vis,st,en,caps,fz,hk=sh
    if t>=en-1e-6:
        k=id(vis)
        if k not in cache: cache.clear(); cache[k]=frame(sh,en-1/FPS)
        fr=freeze(cache[k],t-en); paste(fr,LOGO,858,120 if not hk else 60); return fr
    fr=frame(sh,t); over(fr,sh,t); return fr
if mode=='stills':
    ims=[]
    for sh in SH:
        vis,st,en,caps,fz,hk=sh; ims.append(shotframe(sh,st+(en-st)*.62))
        if fz: ims.append(shotframe(sh,en+.6))
    c=8; rr=(len(ims)+c-1)//c; G=np.full((rr*490,c*275,3),255,np.uint8)
    for i,m in enumerate(ims): s=cv2.resize(m,(270,480),interpolation=cv2.INTER_AREA); G[i//c*490:i//c*490+480,i%c*275:i%c*275+270]=s
    cv2.imwrite(O+'stills.jpg',G); cv2.imwrite(O+'big.jpg',np.hstack([ims[int(x)] for x in sys.argv[3].split(',')]) if len(sys.argv)>3 else ims[0])
else:
    mix(); L=open(O+'l.txt','w'); only=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else None
    for i,sh in enumerate(SH):
        L.write(f"file 's{i:02d}.mp4'\n")
        if only is not None and i not in only: continue
        n=round((sh[2]+sh[4]-sh[1])*FPS); tmp=O+f't{i:02d}.mp4'
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-video_track_timescale','15360',tmp],stdin=subprocess.PIPE)
        for f in range(n): p.stdin.write(shotframe(sh,sh[1]+f/FPS).tobytes())
        p.stdin.close(); assert p.wait()==0; os.rename(tmp,O+f's{i:02d}.mp4')
    L.close(); out=R+'out/'+v['out']+'.mp4'
    subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-i',O+'l.txt','-i',O+'m.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],check=True); print(out)
