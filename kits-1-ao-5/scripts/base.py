from eng import *
A={};LG=''
C=['#e63e7b','#17a354','#2b6be4','#f28a16','#8a3fd6'];L=['#ffd9e6','#cdf3dc','#d6e4ff','#ffe6c7','#e8d9ff'];PG=[876,415,372,265,289]
O=['1º','2º','3º','4º','5º']
T=[['Letra inicial','Sílabas','Contagem','Dezena e unidade','Corpo humano','Família','Escola','Estações do ano'],
['Caça-palavras','Pontuação','Números até 999','Sistema monetário','Plantas','Linha do tempo','Cantigas','Sólidos geométricos'],
['Interpretação','R e RR, S e SS','Multiplicação','Material dourado','Planeta Terra','Regiões do Brasil','Unidade de milhar','Matéria-prima'],
['Fábulas e contos','Frações','Medidas','Dezena de milhar','Cadeia alimentar','Mapas','Parágrafos','Simetria'],
['Substantivos','Tempos verbais','Frações equivalentes','Plano cartesiano','Corpo humano','Ciclo da água','Números decimais','Ordem dos milhões']]
T[3][7]='Prismas e pirâmides';T[4][4]='Sistema digestório'
M=['Português','Matemática','Ciências','História','Geografia','Ensino Religioso']
def ft(bg,fg,cta,cfg,f='poppins',sub='+ de 2.000 páginas · BNCC · 100% editável'):
    return d(0,1170,1080,180,f'background:{bg};z-index:5')+f'<div id=lg style="position:absolute;left:32px;top:1204px;background:#fff;border-radius:18px;padding:11px 13px;z-index:9;line-height:0"><img src="logo.png" style="height:80px"></div>'+'<div style="position:absolute;z-index:6;left:0;top:0">'+tx(228,1190,550,70,54,f,fg,'Kits 1º ao 5º Ano','white-space:nowrap',al='l')+tx(228,1264,560,46,25,'poppins',fg,sub,'white-space:nowrap',al='l',wt=500)+'</div><div style="position:absolute;right:32px;top:1170px;height:180px;display:flex;align-items:center;z-index:7">'+btn(cta,cfg,'poppins',27,ex='padding:20px 24px')+'</div>'
def S(n,x,y,w,r=0,ex=''):return im(f'p/{n}.jpg',x,y,w,round(w*1.414),r,'box-shadow:0 10px 26px rgba(0,0,0,.35);'+ex)
def chip(x,y,w,t,bg,fg,s=27,h=52,f='poppins',r=26,ex=''):return tx(x,y,w,h,s,f,fg,t,f'background:{bg};border-radius:{r}px;padding:0 12px;box-sizing:border-box;'+ex,wt=max([q for q in FN[f] if int(q)<=700],key=int))
def ul(x,y,w,it,s,c,f='poppins',step=None,mk='•',mc=None,wt=600):
    step=step or int(s*1.5);return ''.join(tx(x,y+i*step,w,step,s,f,c,f'<span style="color:{mc or c}">{mk}</span> {t}' if mk else t,al='l',wt=wt) for i,t in enumerate(it))
def bal(x,y,w,h,bg,tip=None,r=44,bd=''):
    # balão de fala; tip=(x1,y1,x2,y2,x3,y3)
    t='' if not tip else f'<svg style="position:absolute;left:0;top:0" width=1080 height=1350><polygon points="{tip[0]},{tip[1]} {tip[2]},{tip[3]} {tip[4]},{tip[5]}" fill="{bg}"/></svg>'
    return t+d(x,y,w,h,f'background:{bg};border-radius:{r}px;{bd}')
def foto(n,x,y,w,h,pos='center'):return d(x,y,w,h,f"background:url('c_{n}.jpg') {pos}/cover")
def five(y,ns,w=196,f='poppins',lab=True,bg=None,x0=20,g=211,s=30):
    # 5 folhas, uma por ano, com faixa do ano e páginas
    o=''
    for i,n in enumerate(ns):
        x=x0+i*g;o+=S(f'{i+1}-{n}',x,y,w)
        if lab:o+=chip(x,y+round(w*1.414)+8,w,f'{O[i]} ano',C[i],'#fff',s,46,f,12)+tx(x,y+round(w*1.414)+56,w,40,27,'poppins',bg or '#111',f'{PG[i]} páginas',wt=700)
    return o
