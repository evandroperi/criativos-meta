from eng import *
import math
NM='Matemática Ensino Médio';NS='516 páginas · PDF e PowerPoint · BNCC'
SHD='box-shadow:0 20px 46px rgba(0,0,0,.42);'
def pg(n,x,y,w,r=0,ex=SHD,z=1):return im(f'pg/{n:02d}.png',x,y,w,None,r,f'z-index:{z};border-radius:4px;'+ex)
def win(n,x,y,w,h,W,ox=0,oy=0,ex='',z=1,r=0):
    # W: largura da folha inteira na tela; ox,oy: canto na folha original (892x1260)
    k=W/892;return d(x,y,w,h,f'overflow:hidden;background:#fff;z-index:{z};transform:rotate({r}deg);'+ex,f'<img src="pg/{n:02d}.png" style="position:absolute;left:{-ox*k}px;top:{-oy*k}px;width:{W}px">')
def box(x,y,w,h,bg='#fff',r=22,ex=''):return d(x,y,w,h,f'background:{bg};border-radius:{r}px;{ex}')
def chip(x,y,w,t,bg,fg,s=30,h=58,f='poppins',ex=''):return d(x,y,w,h,f'background:{bg};border-radius:{h//2}px;z-index:4;{ex}')+tx(x+12,y,w-24,h,s,f,fg,t,'z-index:5;white-space:nowrap;'+ex)
def S(c,z=0):return f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1350" style="position:absolute;left:0;top:0;z-index:{z}">{c}</svg>'
def pth(p,st,w,f='none',ex=''):return f'<path d="{p}" fill="{f}" stroke="{st}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {ex}/>'
def foot(bg,fg,cta,cfg,f='gabarito',k=1,sub=None,H=150,fs=44):
    Y=1350-H;sub=sub or NS
    lg=lambda x,y,w,h:f'<div id=lg style="position:absolute;z-index:19;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;border-radius:18px;display:flex;align-items:center;justify-content:center"><img src="logo.png" style="max-width:{w-18}px;max-height:{h-12}px"></div>'
    b=lambda x,y,w,h,s=30:d(x,y,w,h,f'z-index:17;background:{cta};border-radius:{h//2}px')+tx(x+10,y,w-20,h,s,f,cfg,'VER DETALHES','z-index:18;white-space:nowrap')
    o=d(0,Y,1080,H,f'z-index:15;background:{bg}') if k!=3 else d(24,Y-14,1032,H-8,f'z-index:15;background:{bg};border-radius:34px;box-shadow:0 14px 34px rgba(0,0,0,.4)')
    if k==3:Y-=18
    if k in(1,3):
        x0=26 if k==1 else 44
        return o+lg(x0,Y+20,186,110)+tx(x0+206,Y+22,(530 if k==1 else 500),58,fs,f,fg,NM,'z-index:16;white-space:nowrap','l')+tx(x0+206,Y+82,(530 if k==1 else 500),42,24,'poppins',fg,sub,'z-index:16;white-space:nowrap','l',wt=500)+b(1080-x0-268,Y+41,268,68)
    return o+tx(36,Y+22,540,58,fs,f,fg,NM,'z-index:16;white-space:nowrap','l')+tx(36,Y+82,540,42,24,'poppins',fg,sub,'z-index:16;white-space:nowrap','l',wt=500)+b(594,Y+41,268,68)+lg(872,Y+20,184,110)
T={1:[('Números e medidas','potências de 10, notação científica, unidades'),('Razão e porcentagem','regra de três, descontos, inflação e IDH'),('O que é função','domínio, imagem, gráfico, taxa de variação'),('Função afim e PA','reta, zero da função, progressão aritmética'),('Função quadrática','parábola, zeros, vértice, máximo e mínimo'),('Exponencial e PG','crescimento, equações, progressão geométrica'),('Logaritmos','propriedades, equações, pH e terremotos'),('Pesquisa e gráficos','média, mediana, moda, desvio-padrão')],
2:[('Triângulos','Pitágoras, seno, cosseno e tangente'),('Funções trigonométricas','círculo, seno, cosseno e ondas'),('Sistemas lineares','retas, soluções e enigmas'),('Áreas e polígonos','círculo, setor, polígonos e mosaicos'),('Movimentos e mapas','translação, reflexão, rotação, homotetia'),('Geometria espacial','prisma, cilindro, pirâmide, cone, esfera'),('Análise combinatória','princípio multiplicativo, senhas, Pascal'),('Probabilidade','dados, moedas, sorteios e eventos')],
3:[('Matemática financeira','juros simples e compostos, SAC e Price'),('Estatística','quartis, box plot e desvio-padrão'),('Probabilidade e decisões','risco, ganho médio e estratégia'),('Geometria analítica','distância, reta e circunferência'),('Dados e previsões','nuvem de pontos e correlação'),('Algoritmos','fluxograma, laços e Python'),('Revisão das funções','as 6 famílias e seus gráficos'),('Geometria e medidas','planta baixa, escala, áreas e volumes')]}
A={}
def add(n,bg,h,ft):A[f'{n:02d}']=(bg,h+ft,'')
