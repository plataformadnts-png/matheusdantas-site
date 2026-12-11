import sys; sys.path.insert(0,'/home/claude/matheusdantas-site/tools')
from base import *
import shutil
S='/tmp/claude-0/-home-claude-matheusdantas-site/c3fb9ed2-134f-5682-9d88-ba536e8e1400/scratchpad'; OUT=S+'/out5/'
W,H=1080,1350
HDR=Image.open('/home/claude/matheusdantas-site/posts/personal_1.jpg').crop((0,150,1080,275))
shutil.copy(S+'/out4/foco_1.jpg',OUT+'indica_1.jpg')

def card(d,im,y,title,channel,url,thumb=None):
    x0,x1=70,W-70; cw=x1-x0; ph=int(cw*9/16) if thumb is None else int(cw*thumb.height/thumb.width)
    ft=F(INTER_B,38); th=measure(d,title,ft,cw-60,1.22)
    ch=ph+30+th+(44 if channel else 0)+70
    d.rounded_rectangle((x0,y,x1,y+ch),radius=28,fill=(255,255,255),outline=(220,218,212),width=2)
    pl=Image.new('RGB',(cw,ph),(18,18,18)).convert('RGBA'); gl=Image.new('L',(cw,ph),0); ImageDraw.Draw(gl).ellipse((cw*.1,-ph*.3,cw*.9,ph*.8),fill=70); gl=gl.filter(ImageFilter.GaussianBlur(90))
    pl.alpha_composite(Image.merge('RGBA',[Image.new('L',(cw,ph),255)]*3+[gl])); dp=ImageDraw.Draw(pl)
    cx,cy=cw/2,ph/2; dp.rounded_rectangle((cx-80,cy-56,cx+80,cy+56),radius=28,fill=(230,33,23)); dp.polygon([(cx-20,cy-30),(cx-20,cy+30),(cx+32,cy)],fill=(255,255,255))
    if thumb is not None:
        pl=place(thumb,cw,ph,.5,.5).convert('RGBA'); dp=ImageDraw.Draw(pl); cx,cy=cw-70,60; dp.rounded_rectangle((cx-46,cy-32,cx+46,cy+32),radius=16,fill=(230,33,23)); dp.polygon([(cx-12,cy-17),(cx-12,cy+17),(cx+19,cy)],fill=(255,255,255))
    m=Image.new('L',(cw,ph),0); ImageDraw.Draw(m).rounded_rectangle((0,0,cw,ph+40),radius=28,fill=255); im.paste(pl.convert('RGB'),(x0,y),m)
    yy=draw_rich(d,(x0+30,y+ph+28),title,ft,cw-60,(20,20,20),hlc=(20,20,20),lh=1.22)+8
    if channel: d.text((x0+30,yy),channel,font=F(INTER,30),fill=(90,90,90)); yy+=44
    d.text((x0+30,yy+6),url,font=F(INTER_SB,28),fill=(130,130,130))

def tweet(i,n,text,title,channel,url,name,thumb=None):
    im=Image.new('RGB',(W,H),OFF); im.paste(HDR,(0,40)); d=ImageDraw.Draw(im)
    y=draw_rich(d,(70,215),text,F(INTER,40),W-140,(20,20,20),hlc=(20,20,20),lh=1.38)+40
    if title: card(d,im,y,title,channel,url,thumb)
    pagenum(d,i,n); im.save(OUT+name,quality=94)

n=6
tweet(2,n,'01. Pra colocar a rotina em ordem.\n\nSe a sua semana vive desandando, começa pelo básico. Esse vídeo lista 10 hábitos simples que quase ninguém mantém.','O BÁSICO que NINGUÉM FAZ (10 hábitos para colocar sua vida em ordem)','NeuroVox','youtube.com','indica_2.jpg',Image.open(S+'/ig/yt1.jpg'))
tweet(3,n,'02. Pra repensar o seu "eu sempre fui assim".\n\nA imagem que você tem de si mesmo decide o que você acha que consegue fazer. Esse aqui mexe nisso em 22 minutos.','Em 22 minutos vou destruir a imagem que você tem de si mesmo','Dr. João','youtube.com','indica_3.jpg',Image.open(S+'/ig/yt2.jpg'))
tweet(4,n,'03. Pra escolher melhor o que consumir.\n\nFoco também é o que você deixa entrar na cabeça. Uma psicóloga explica a diferença entre ler, ver TV e rolar o feed.','O que LIVROS, TV e REDES SOCIAIS fazem com o seu CÉREBRO | Psicóloga Explica','Lisa Guerra','youtube.com','indica_4.jpg',Image.open(S+'/ig/yt3.jpg'))
tweet(5,n,'04. Pra começar um hábito pequeno.\n\nVocê não precisa mudar tudo em janeiro. Precisa de um passo tão pequeno que dê pra repetir amanhã.','Hábitos Atômicos: Como pequenos passos mudam tudo!','Ana Gusmão','youtube.com','indica_5.jpg',Image.open(S+'/ig/yt4.jpg'))
tweet(6,n,'Todo dia eu trago uma seleção nova.\n\nMe segue pra não perder a parte 2.\n\nComenta LISTA que eu te mando os links dos 4 vídeos na DM.',None,None,None,'indica_6.jpg')

fs=['indica_%d.jpg'%i for i in range(1,7)]; ims=[Image.open(OUT+f) for f in fs]; hh=400
tl=[x.resize((int(x.width*hh/x.height),hh)) for x in ims]; cs=Image.new('RGB',(sum(x.width for x in tl)+10*len(tl),hh),(255,255,255)); x=0
for q in tl: cs.paste(q,(x,0)); x+=q.width+10
cs.save(S+'/sheet5.jpg',quality=85); print('ok')
