import sys; sys.path.insert(0,'/home/claude/matheusdantas-site/tools')
from base import *
S='/tmp/claude-0/-home-claude-matheusdantas-site/f6fefbd8-b37b-5f2a-874b-c1416d5565c0/scratchpad'
OUT=S+'/out/'; import os; os.makedirs(OUT,exist_ok=True)
W,H=1080,1350
ph={k:Image.open(f'{S}/stock/{k}.jpg').convert('RGB') for k in ['consult','video','aula','plano']}
ph['cansada']=Image.open(f'{S}/stock/cansada.png').convert('RGB').resize((1224,816),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2))
HDR=Image.open('/home/claude/matheusdantas-site/posts/personal_1.jpg').crop((0,150,1080,275))

def dark_cover(photo,fx,fy,tag,title,sub,i,n,name,h=H,photo_h=None):
    im=Image.new('RGB',(W,h),BLACK); p=place(photo,W,photo_h or int(h*.72),fx,fy); im.paste(p,(0,0))
    im=im.convert('RGBA'); im.alpha_composite(grad(W,h,int(h*.25),int(h*.68)),(0,0)); im.alpha_composite(grad(W,160,0,160,a0=170,a1=0)); d=ImageDraw.Draw(im)
    handle(d,(200,200,200)); ft=F(LORA_B,62); fs=F(INTER,26)
    th=measure(d,title,ft,W-140,1.12); sh=measure(d,sub,fs,W-140,1.4)
    y=h-120-sh-th-30-(70 if tag else 0)
    if tag: y=pill(d,(70,y),tag)+28
    y=draw_rich(d,(70,y),title,ft,W-140,(255,255,255),lh=1.12)+22
    draw_rich(d,(70,y),sub,fs,W-140,(200,200,200),lh=1.4)
    if n: pagenum(d,i,n,(170,170,170),H=h)
    im.convert('RGB').save(OUT+name,quality=93)

def light_step(num,label,title,body,note,i,n,name):
    im=Image.new('RGB',(W,H),OFF); d=ImageDraw.Draw(im); handle(d)
    d.text((66,120),str(num),font=F(LORA_B,230),fill=YEL_D)
    y=430; d.text((70,y),label.upper(),font=F(INTER_B,22),fill=YEL_D); y+=50
    y=draw_rich(d,(70,y),title,F(LORA_B,56),W-140,BLACK,hlc=YEL_D,lh=1.15)+30
    d.line((70,y,170,y),fill=BLACK,width=3); y+=40
    y=draw_rich(d,(70,y),body,F(LORA_R,34),W-140,(60,60,60),hlc=YEL_D,lh=1.45)+40
    if note:
        f=F(INTER,26); nh=measure(d,note,f,W-200,1.4)
        by=max(y,H-140-nh-56); d.rounded_rectangle((70,by,W-70,by+nh+56),radius=16,fill=(232,229,220))
        draw_rich(d,(100,by+28),note,f,W-200,BLACK,hlc=YEL_D,lh=1.4)
    pagenum(d,i,n); im.save(OUT+name,quality=93)

def dark_text(title,body,i,n,name,cta=None,h=H,extra=None):
    im=Image.new('RGB',(W,h),BLACK); d=ImageDraw.Draw(im); handle(d,(130,130,130))
    ft=F(LORA_B,64); fb=F(LORA_R,34)
    tot=measure(d,title,ft,W-140,1.15)+40+measure(d,body,fb,W-140,1.45)+(140 if cta else 0)
    y=(h-tot)//2-(40 if extra else 0)
    y=draw_rich(d,(70,y),title,ft,W-140,(255,255,255),lh=1.15)+40
    y=draw_rich(d,(70,y),body,fb,W-140,(205,205,205),lh=1.45)+50
    if cta:
        f=F(INTER_B,30); tw=d.textlength(cta,font=f)
        d.rounded_rectangle((70,y,70+tw+60,y+80),radius=40,fill=YEL); d.text((100,y+22),cta,font=f,fill=BLACK)
    if n: pagenum(d,i,n,(130,130,130),H=h)
    return im,d

def tweet(text,photo,fx,fy,i,n,name):
    im=Image.new('RGB',(W,H),OFF); im.paste(HDR,(0,40)); d=ImageDraw.Draw(im)
    y=draw_rich(d,(70,220),text,F(INTER,42),W-140,(20,20,20),hlc=(20,20,20),lh=1.42)+40
    ih=H-y-110; p=rounded(place(photo,W-140,ih,fx,fy),28); im.paste(p,(70,y),p)
    pagenum(d,i,n); im.save(OUT+name,quality=93)

# ---------- POST (12h) escada de ofertas v2 - ganchos fortes, texto curto, escada gráfica
n=6
def stairs(d,x0,yb,active,sw=150,sh=95,on=YEL,off=(222,219,210),lab=None):
    for k in range(4):
        x=x0+k*sw; top=yb-sh*(k+1)
        c=on if (active=='all' or k==active) else off
        d.rectangle((x,top,x+sw-8,yb),fill=c)
        if lab: d.text((x+18,top+16),str(k+1),font=F(INTER_B,30),fill=BLACK if c==on else lab)

def cover2(photo,name):
    im=Image.new('RGB',(W,H),BLACK); im.paste(place(photo,W,820,.42,.3),(0,0))
    im=im.convert('RGBA'); im.alpha_composite(grad(W,H,380,820)); im.alpha_composite(grad(W,160,0,160,a0=170,a1=0)); d=ImageDraw.Draw(im)
    handle(d,(200,200,200))
    y=pill(d,(70,800),'PRA MÉDICOS DE EMAGRECIMENTO E HORMÔNIO',size=22)+30
    y=draw_rich(d,(70,y),'Você só vende consulta.',F(LORA_B,92),W-140,(255,255,255),lh=1.05)+6
    draw_rich(d,(70,y),'*Por isso não vende.*',F(LORA_B,92),W-140,(255,255,255),lh=1.05)
    d.text((70,H-95),'Arrasta  →',font=F(INTER_SB,26),fill=YEL); pagenum(d,1,n,(170,170,170))
    im.convert('RGB').save(OUT+name,quality=93)

def step2(k,label,title,body,i,name,photo,fx=.5,fy=.4):
    im=Image.new('RGB',(W,H),OFF); d=ImageDraw.Draw(im); handle(d)
    p=rounded(place(photo,W-140,600,fx,fy),28); im.paste(p,(70,110),p)
    pill(d,(100,650),f'DEGRAU {k+1} DE 4 · {label.upper()}',size=22)
    y=draw_rich(d,(70,770),title,F(LORA_B,92),W-140,BLACK,hlc=YEL_D,lh=1.04)+30
    draw_rich(d,(70,y),body,F(INTER,34),W-460,(60,60,60),hlc=YEL_D,lh=1.38)
    sw,sh=80,52; x0=W-70-4*sw; yb=H-100
    for j in range(4):
        d.rectangle((x0+j*sw,yb-sh*(j+1),x0+j*sw+sw-6,yb),fill=BLACK if j==k else (225,222,213))
    d.rectangle((x0+k*sw,yb-sh*(k+1),x0+k*sw+sw-6,yb-sh*(k+1)+10),fill=YEL)
    pagenum(d,i,n); im.save(OUT+name,quality=93)

cover2(ph['cansada'],'escada_1.jpg')
step2(0,'Conteúdo grátis','Primeiro, *ensine.*','Post, live e um guia gratuito. Educa sem prometer resultado.',2,'escada_2.jpg',ph['video'],.5,.3)
step2(1,'Aula em grupo','Depois, *aproxime.*','Uma aula online mostrando como é o seu acompanhamento.',3,'escada_3.jpg',ph['aula'],.5,.4)
step2(2,'Consulta','Aí sim, a *consulta.*','Com página que explica formato, duração e como agendar.',4,'escada_4.jpg',ph['consult'],.5,.35)
step2(3,'Acompanhamento','E por fim, o *programa.*','Começo, meio e fim. Método, nunca resultado garantido.',5,'escada_5.jpg',ph['plano'],.5,.4)
im=Image.new('RGB',(W,H),BLACK); d=ImageDraw.Draw(im); handle(d,(130,130,130))
stairs(d,70,700,'all',sw=235,sh=120,lab=BLACK)
y=draw_rich(d,(70,770),'Quantos degraus o *seu* perfil tem?',F(LORA_B,76),W-140,(255,255,255),lh=1.08)+40
f=F(INTER_B,34); t='Comenta ESCADA'; tw=d.textlength(t,font=f)
d.rounded_rectangle((70,y,70+tw+70,y+90),radius=45,fill=YEL); d.text((105,y+24),t,font=f,fill=BLACK)
d.text((70,y+120),'e recebe o modelo pro seu consultório.',font=F(INTER,30),fill=(200,200,200))
pagenum(d,6,n,(130,130,130)); im.save(OUT+'escada_6.jpg',quality=93)

# ---------- STORY 1080x1920
SH=1920
SH=1920
def story_photo(photo,fx,fy,tag,title,sub,name):
    im=Image.new('RGB',(W,SH),BLACK); p=place(photo,W,1300,fx,fy); im.paste(p,(0,0))
    im=im.convert('RGBA'); im.alpha_composite(grad(W,SH,500,1250)); im.alpha_composite(grad(W,260,0,260,a0=170,a1=0)); d=ImageDraw.Draw(im)
    d.text((70,140),'@matheusdantasdesigner',font=F(INTER_SB,24),fill=(220,220,220))
    ft=F(LORA_B,70); fs=F(INTER,30)
    y=1180; y=pill(d,(70,y),tag,size=24)+34
    y=draw_rich(d,(70,y),title,ft,W-140,(255,255,255),lh=1.14)+30
    draw_rich(d,(70,y),sub,fs,W-140,(200,200,200),lh=1.4)
    im.convert('RGB').save(OUT+name,quality=93)
story_photo(ph['consult'],.5,.35,'NOVO NO FEED · MÉDICOS','Você só vende consulta. *Por isso não vende.*','Os 4 degraus que faltam no seu perfil. Toca no post e comenta ESCADA.','story_0212.jpg')
fs=['escada_%d.jpg'%i for i in range(1,7)]+['story_0212.jpg']
ims=[Image.open(OUT+f) for f in fs]; ims=[i.resize((int(i.width*400/i.height),400)) for i in ims]
sh=Image.new('RGB',(sum(i.width for i in ims)+10*len(ims),400),'white'); x=0
for i in ims: sh.paste(i,(x,0)); x+=i.width+10
sh.save(S+'/sheet.jpg',quality=85); print('done')
