from eng import *
import glob,sys
NM='Português Ensino Médio';NS='519 páginas · PDF e PowerPoint · BNCC'
def P(s,p,hi=0):return f'{"hi" if hi else "pg"}/s{s}-{p:03d}.jpg'
_a={}
for f in glob.glob('art/*'):
    q=os.path.basename(f).rsplit('.',1)[0].split('-');_a[(int(q[0]),int(q[2]))]=f
def Ar(s,i):return _a[(s,i)]
SHD='box-shadow:0 18px 40px rgba(0,0,0,.38);'
def pg(s,p,x,y,w,r=0,ex=SHD,z=1):return im(P(s,p),x,y,w,None,r,f'z-index:{z};'+ex)
def win(src,x,y,w,h,W,ox=0,oy=0,ex=''):  # janela sobre a página: W largura da página, ox/oy deslocamento em px
    return d(x,y,w,h,'overflow:hidden;background:#fff;'+ex,f'<img src="{src}" style="position:absolute;left:{-ox}px;top:{-oy}px;width:{W}px">')
def art(s,i,x,y,w,h,ex='',pos='center'):return f'<img src="{Ar(s,i)}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;object-fit:cover;object-position:{pos};{ex}">'
def card(x,y,w,h,bg='#fff',r=22,ex=''):return d(x,y,w,h,f'background:{bg};border-radius:{r}px;{ex}')
def chip(x,y,w,t,bg,fg,s=30,h=58,f='poppins',wt=700,ex=''):return d(x,y,w,h,f'background:{bg};border-radius:{h//2}px;{ex}')+tx(x+14,y,w-28,h,s,f,fg,t,ex,wt=wt if str(wt) in FN[f] else None)
def foot(bg,fg,cta,cfg,f='archivo-black',k=1,sub=None,H=164,fs=40):
    Y=1350-H;sub=sub or NS
    lg=lambda x,y,w,h:f'<div id=lg style="position:absolute;z-index:9;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;border-radius:18px;display:flex;align-items:center;justify-content:center"><img src="logo.png" style="max-width:{w-22}px;max-height:{h-14}px"></div>'
    b=lambda x,y,w,h,s=29:d(x,y,w,h,f'z-index:7;background:{cta};border-radius:{h//2}px')+tx(x+10,y,w-20,h,s,f,cfg,'VER DETALHES','z-index:8;white-space:nowrap')
    o=d(0,Y,1080,H,f'z-index:5;background:{bg}') if k!=3 else d(28,Y,1024,H-22,f'z-index:5;background:{bg};border-radius:30px;box-shadow:0 14px 34px rgba(0,0,0,.35)')
    if k==3:Y-=10
    if k in(1,3):
        x0=30 if k==1 else 50
        return o+lg(x0,Y+26,178,112)+tx(x0+198,Y+28,(520 if k==1 else 478),56,fs,f,fg,NM,'z-index:6;white-space:nowrap','l')+tx(x0+198,Y+90,(520 if k==1 else 478),44,22,'poppins',fg,sub,'z-index:6;white-space:nowrap','l',wt=500)+b(1080-x0-268,Y+48,268,68)
    if k==2: # nome à esquerda, logo à direita
        return o+tx(40,Y+20,530,58,fs,f,fg,NM,'z-index:6;white-space:nowrap','l')+tx(40,Y+84,560,44,23,'poppins',fg,sub,'z-index:6;white-space:nowrap','l',wt=500)+b(600,Y+48,260,68)+lg(876,Y+26,176,112)
T={1:[('O que é Literatura?','Variação linguística','Crônica'),('Trovadorismo','Funções da linguagem','Playlist comentada'),('Gil Vicente','Figuras de linguagem','Roteiro de cena'),('Camões','Acentuação e ortografia','Soneto'),('Quinhentismo','Pontuação','Relato de viagem'),('Barroco','Ambiguidade e sentido','Texto de opinião'),('Arcadismo','Formação de palavras','Resumo'),('Literatura na internet','Coesão','Checagem de fatos')],
2:[('Romantismo: poesia','Substantivo, artigo e adjetivo','Notícia'),('Romantismo: prosa','Pronomes','Entrevista'),('Machado de Assis','Verbo: tempos e modos','Resenha crítica'),('Aluísio Azevedo','Advérbio e vozes do verbo','Fotorreportagem'),('Olavo Bilac','Preposição e conjunção','Campanha'),('Cruz e Sousa','Sujeito e predicado','Videopoema'),('Eça de Queirós','Complementos verbais e nominais','Divulgação científica'),('Vozes negras do século XIX','Adjuntos, aposto e vocativo','Carta aberta')],
3:[('Pré-Modernismo','Orações coordenadas','Artigo de opinião'),('Semana de 22','Subordinadas substantivas','Manifesto'),('Modernismo: 1ª fase','Subordinadas adjetivas','Paródia'),('Fernando Pessoa','Subordinadas adverbiais','Comentário crítico'),('Graciliano Ramos','Concordância','Editorial'),('Clarice e Guimarães Rosa','Regência e crase','Relatório de pesquisa'),('África e Brasil hoje','Colocação pronominal','Seminário'),('Slam e cordel','Coesão e paralelismo','Dissertação')]}
OP={1:[588,2410,4720,6644,8472,10254,12089,13896],2:[617,2527,4402,6456,8312,10311,12555,14459],3:[618,2427,4269,6098,7914,9739,11636,13464]}
A={}
def add(n,bg,h,ft):A[f'{n:02d}']=(bg,h+ft,'')
