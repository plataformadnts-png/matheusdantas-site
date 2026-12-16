# Carrossel humor "Seguidores" 17/12 (formato de referencia: duas caretas por lamina; textos proprios)
import sys; sys.path.insert(0,'/home/claude/matheusdantas-site/tools')
from base import *
P='/home/claude/matheusdantas-site/posts/'; W,H=1080,1350
A=Image.open(P+'careta_joinha.jpg').convert('RGB'); B=Image.open(P+'careta_testa.jpg').convert('RGB')
PANEL=(239,241,245); GR=(22,146,72); RD=(220,44,54); RH=671
def label(im,cx,bottom,lines,size=37):
    d=ImageDraw.Draw(im); f=F(INTER_B,size); lh=size+22; y=bottom-lh*len(lines)
    for k,l in enumerate(lines):
        w=d.textlength(l,font=f); d.rounded_rectangle((cx-w/2-18,y+k*lh,cx+w/2+18,y+(k+1)*lh+2),radius=12,fill=(255,255,255))
    for k,l in enumerate(lines): d.text((cx,y+k*lh+lh/2),l,font=f,fill=(15,15,15),anchor='mm')
def slide(i,ok,n1,bad,n2,N=7):
    im=Image.new('RGB',(W,H),(255,255,255)); d=ImageDraw.Draw(im)
    for r,(ph,tx,num,c) in enumerate(((A,ok,n1,RD),(B,bad,n2,GR))):
        y=r*(RH+8); im.paste(place(ph,540,RH),(0,y)); d.rectangle((540,y,W,y+RH),fill=PANEL)
        label(im,270,y+RH-26,tx)
        d.text((594,y+RH/2-74),'Seguidores',font=F(INTER_SB,44),fill=(110,116,128),anchor='lm')
        d.text((590,y+RH/2+20),num,font=F(INTER_B,108 if len(num)<7 else 100),fill=c,anchor='lm')
    d.text((W-40,H-40),'@matheusdantasdesigner',font=F(INTER,22),fill=(150,155,165),anchor='rm')
    im.save(P+f'perola_{i}.jpg',quality=94); return im
X=[]
X.append(slide(1,['“Posta com','constância”'],'-87',['“Posta às 3h33 da','manhã e VIRALIZA?!”'],'+1.386'))
X.append(slide(2,['“Responde o direct','do paciente”'],'-124',['“Curte o próprio post','7 vezes e o algoritmo','TE OBEDECE?!”'],'+2.870'))
X.append(slide(3,['“Arruma a sua bio”'],'-163',['“Troca a foto na lua','cheia e LOTA','a agenda?!”'],'+4.015'))
X.append(slide(4,['“Mostra como é','a sua consulta”'],'-198',['“Dança apontando pro','nada e VENDE','dormindo?!”'],'+6.390'))
X.append(slide(5,['“Entende o seu','público primeiro”'],'-251',['“Cola essa hashtag','SECRETA e acorda','FAMOSO?!”'],'+9.742'))
X.append(slide(6,['“Marca forte','leva tempo”'],'-340',['“Fiquei RICO com','1 post e um','ring light?!”'],'+12.508'))
im=place(B,W,H); label(im,W/2,H-120,['Qual foi a maior pérola','de marketing que já te falaram?'],54); im.save(P+'perola_7.jpg',quality=94); X.append(im)
# story
st=Image.new('RGB',(W,1920),BLACK); c=X[0].resize((920,1150),Image.LANCZOS); st.paste(c,(80,330)); d=ImageDraw.Draw(st)
d.text((W/2,235),'O algoritmo e eu temos gostos diferentes.',font=F(INTER_B,44),fill=(255,255,255),anchor='mm')
d.rounded_rectangle((290,1540,790,1640),radius=50,fill=YEL); d.text((W/2,1590),'Post novo no feed',font=F(INTER_B,42),fill=BLACK,anchor='mm')
st.save(P+'story_1712.jpg',quality=93); X.append(st)
tl=[x.resize((int(x.width*560/x.height),560)) for x in X]; cs=Image.new('RGB',(sum(t.width for t in tl[:4])+30,1130),(255,0,255))
for r in (0,1):
    x=0
    for q in tl[r*4:r*4+4]: cs.paste(q,(x,r*570)); x+=q.width+10
cs.save(sys.argv[1],quality=88)
