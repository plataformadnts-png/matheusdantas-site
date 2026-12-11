import sys; sys.path.insert(0,'/home/claude/matheusdantas-site/tools')
from base import *
from PIL import ImageOps
import numpy as np
S='/tmp/claude-0/-home-claude-matheusdantas-site/c3fb9ed2-134f-5682-9d88-ba536e8e1400/scratchpad'; OUT=S+'/out4/'; IG=S+'/ig/'
W,H=1080,1350; WH=(255,255,255); GR=(225,222,215)
HAN='@matheusdantasdesigner'

def handle_c(d,y,col=(235,235,235)):
    f=F(INTER_SB,24); d.text(((W-d.textlength(HAN,font=f))/2,y),HAN,font=f,fill=col)
def dots(d,i,n=6,y=H-34):
    for k in range(n):
        x=W/2-(n*16)/2+k*16; d.ellipse((x,y,x+7,y+7),fill=WH if k==i else (150,150,150))

def coeffs(dst,src):
    A=[];B=[]
    for (x,y),(X,Y) in zip(dst,src):
        A.append([x,y,1,0,0,0,-X*x,-X*y]); A.append([0,0,0,x,y,1,-Y*x,-Y*y]); B+= [X,Y]
    return np.linalg.solve(np.array(A,float),np.array(B,float)).tolist()

# ---- cena do notebook (foto do Adobe Stock)
src=Image.open(S+'/stock/laptop.jpg').convert('RGB')
x0=870; sc=W/810
scene=src.crop((x0,0,x0+810,1013)).resize((W,H),Image.LANCZOS)
scene=Image.blend(scene,Image.new('RGB',(W,H),(30,18,8)),0.30)
Q=[((1150-x0)*sc,452*sc),((1560-x0)*sc,448*sc),((1505-x0)*sc,738*sc),((1082-x0)*sc,715*sc)]
SW,SHh=1280,800
def put_screen(base,scr):
    c=coeffs([(0,0),(SW,0),(SW,SHh),(0,SHh)],Q)  # maps output->input? need inverse
    c=coeffs(Q,[(0,0),(SW,0),(SW,SHh),(0,SHh)])
    w=scr.convert('RGBA').transform((W,H),Image.PERSPECTIVE,c,Image.BICUBIC)
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon(Q,fill=255); m=m.filter(ImageFilter.GaussianBlur(0.8))
    base.paste(w.convert('RGB'),(0,0),m); return base

def video_screen(title,channel,dur,hue):
    s=Image.new('RGB',(SW,SHh),(0,0,0)); g=Image.new('RGB',(SW,SHh),hue)
    s=Image.blend(s,g,1); s=s.convert('RGBA'); s.alpha_composite(grad(SW,SHh,int(SHh*.25),SHh,a1=245)); d=ImageDraw.Draw(s)
    # luz suave
    gl=Image.new('L',(SW,SHh),0); ImageDraw.Draw(gl).ellipse((SW*.35,-SHh*.4,SW*1.2,SHh*.7),fill=90); gl=gl.filter(ImageFilter.GaussianBlur(120))
    s.alpha_composite(Image.merge('RGBA',[Image.new('L',(SW,SHh),255)]*3+[gl]))
    d=ImageDraw.Draw(s)
    cx,cy=SW/2,SHh*.40; d.ellipse((cx-70,cy-70,cx+70,cy+70),fill=(255,255,255,235)); d.polygon([(cx-22,cy-36),(cx-22,cy+36),(cx+40,cy)],fill=(25,25,25))
    ft=F(INTER_B,58); th=measure(d,title,ft,SW-120,1.12)
    y=SHh-70-th-(46 if channel else 0); draw_rich(d,(60,y),title,ft,SW-120,WH,lh=1.12)
    if channel: d.text((60,SHh-92),channel,font=F(INTER,34),fill=(210,210,210))
    # barra de progresso
    d.rectangle((0,SHh-14,SW,SHh),fill=(80,80,80)); d.rectangle((0,SHh-14,int(SW*.18),SHh),fill=(230,40,40))
    return s.convert('RGB')

def slide(n,head,sub,scr,name,i):
    im=put_screen(scene.copy(),scr).convert('RGBA')
    im.alpha_composite(grad(W,H,0,560,a0=200,a1=0)); d=ImageDraw.Draw(im)
    y=draw_rich(d,(66,84),f'{n:02d}. '+head,F(INTER_B,76),W-120,WH,lh=1.06)+14
    draw_rich(d,(66,y),sub,F(INTER,36),W-120,GR,lh=1.25)
    handle_c(d,H-80); dots(d,i)
    im.convert('RGB').save(OUT+name,quality=94)

V=[('Pra colocar a rotina em ordem','O básico que ninguém faz: 10 hábitos para colocar sua vida em ordem','O BÁSICO que NINGUÉM FAZ (10 hábitos para colocar sua vida em ordem)','','18:42',(70,48,30)),
   ('Pra repensar o seu "eu sempre fui assim"','Em 22 minutos vou destruir a imagem que você tem de si mesmo','Em 22 minutos vou destruir a imagem que você tem de si mesmo','Dr. João','22:04',(42,46,58)),
   ('Pra escolher melhor o que consumir','O que livros, TV e redes sociais fazem com o seu cérebro','O que LIVROS, TV e REDES SOCIAIS fazem com o seu CÉREBRO | Psicóloga Explica','Lisa Guerra','16:37',(60,36,40)),
   ('Pra começar um hábito pequeno','Hábitos Atômicos: como pequenos passos mudam tudo','Hábitos Atômicos: Como pequenos passos mudam tudo!','Ana Gusmão','14:55',(40,52,44))]
for k,(h,sub,t,ch,du,hue) in enumerate(V,1):
    slide(k,h,sub,video_screen(t,ch,du,hue),f'foco_{k+1}.jpg',k)

# ---- CTA no notebook
scr=Image.new('RGB',(SW,SHh),(244,236,222)); d=ImageDraw.Draw(scr); f=F(INTER_SB,62); fb=F(INTER_B,62)
lines=[('Todo dia eu trago',f),('uma seleção nova.',f),('',f),('Me segue pra não perder',f),('a parte 2.',f),('',f),('Comenta LISTA que eu',fb),('te mando os links',fb)]
y=110
for t,ff in lines:
    if t:
        tw=d.textlength(t,font=ff); x=(SW-tw)/2
        if 'LISTA' in t:
            a,b=t.split('LISTA'); d.text((x,y),a,font=ff,fill=(30,30,30)); xa=x+d.textlength(a,font=ff); d.text((xa,y),'LISTA',font=ff,fill=(200,40,60)); d.text((xa+d.textlength('LISTA',font=ff),y),b,font=ff,fill=(30,30,30))
        else: d.text((x,y),t,font=ff,fill=(30,30,30))
    y+=76 if t else 40
im=put_screen(scene.copy(),scr).convert('RGBA'); d=ImageDraw.Draw(im); handle_c(d,H-80); dots(d,5); im.convert('RGB').save(OUT+'foco_6.jpg',quality=94)

# ---- capa
p=ImageOps.exif_transpose(Image.open(IG+'capa_cafe.jpg')).convert('RGB'); bw,bh=p.size; ch=int(bw*1350/1080); top=40
p=p.crop((0,top,bw,top+ch)); box=(int(bw*.65),int(ch*.16),bw,int(ch*.585)); p.paste(p.crop(box).filter(ImageFilter.GaussianBlur(30)),box[:2])
p=p.resize((W,H),Image.LANCZOS).convert('RGBA'); p.alpha_composite(grad(W,H,int(H*.50),int(H*.92),a1=200)); d=ImageDraw.Draw(p)
ft=F(INTER_B,84); title='O que eu assistiria essa semana se quisesse ter mais foco'; th=measure(d,title,ft,W-140,1.04)
y=H-150-th; d.text((70,y-66),'pt. 1',font=F(INTER_B,44),fill=(235,235,235)); draw_rich(d,(70,y),title,ft,W-140,(240,240,240),lh=1.04)
handle_c(d,H-80); dots(d,0); p.convert('RGB').save(OUT+'foco_1.jpg',quality=94)

fs=['foco_%d.jpg'%i for i in range(1,7)]; ims=[Image.open(OUT+f) for f in fs]; hh=400
tl=[x.resize((int(x.width*hh/x.height),hh)) for x in ims]; cs=Image.new('RGB',(sum(x.width for x in tl)+10*len(tl),hh),(255,255,255)); x=0
for q in tl: cs.paste(q,(x,0)); x+=q.width+10
cs.save(S+'/sheet4.jpg',quality=85); print('ok')
