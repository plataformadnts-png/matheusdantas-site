import sys; sys.path.insert(0,'/home/claude/matheusdantas-site/tools')
from base import *
S='/tmp/claude-0/-home-claude-matheusdantas-site/f6fefbd8-b37b-5f2a-874b-c1416d5565c0/scratchpad'
OUT=S+'/out/'; import os; os.makedirs(OUT,exist_ok=True)
W,H=1080,1350
ph={k:Image.open(f'{S}/stock/{k}.jpg').convert('RGB') for k in ['consult']}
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

# ---------- POST (12h) escada de ofertas - médicos emagrecimento/hormônio
n=6
dark_cover(ph['consult'],.5,.35,'ESCADA DE OFERTAS','Seu Instagram só oferece *consulta.* Quem ainda não está pronto vai embora.','Os 4 degraus que levam o seguidor do primeiro post até o acompanhamento. Pra médicos de emagrecimento e saúde hormonal.',1,n,'escada_1.jpg')
light_step(1,'Degrau 1 · Conteúdo gratuito','O que *educa* antes de qualquer venda.','Posts, lives e um material gratuito, como um guia de perguntas pra levar na primeira consulta. É aqui que o seguidor descobre que você explica bem.','Educação em saúde, sim. Promessa de resultado, *nunca.*',2,n,'escada_2.jpg')
light_step(2,'Degrau 2 · Baixo compromisso','Uma aula ou encontro em *grupo.*','Online, gratuita ou de valor simbólico, mostrando como funciona o acompanhamento no seu consultório: como é a primeira consulta, o que você avalia, quanto tempo dura.','Quem assiste chega na consulta já *confiando* no seu método.',3,n,'escada_3.jpg')
light_step(3,'Degrau 3 · A consulta','A consulta com o *caminho* explicado.','Uma página de agendamento que diz como funciona, quanto dura, se é presencial ou online e, se você quiser, o valor: a Resolução CFM nº 2.336/2023 permite divulgar.','Consulta sem explicação parece cara. Com explicação, parece *clara.*',4,n,'escada_4.jpg')
light_step(4,'Degrau 4 · Acompanhamento','Acompanhamento como *programa,* não retorno avulso.','Retornos, canal de dúvidas no horário combinado, avaliações periódicas e material de apoio. Com nome, começo, meio e fim.','Programa com método, sim. Pacote com resultado garantido, *vedado.*',5,n,'escada_5.jpg')
im,d=dark_text('Seu perfil hoje tem *quantos* degraus?','Comenta ESCADA que eu te mando o modelo de escada de ofertas pra consultório de emagrecimento e saúde hormonal.',6,n,'x',cta='Comenta ESCADA')
im.save(OUT+'escada_6.jpg',quality=93)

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
story_photo(ph['consult'],.5,.35,'HOJE 12H','Médico de emagrecimento: seu perfil tem *degraus* ou só a porta da consulta?','Os 4 degraus da escada de ofertas, dentro da Resolução CFM nº 2.336/2023. Ativa o sininho no meu perfil.','story_0212.jpg')
fs=['escada_%d.jpg'%i for i in range(1,7)]+['story_0212.jpg']
ims=[Image.open(OUT+f) for f in fs]; ims=[i.resize((int(i.width*400/i.height),400)) for i in ims]
sh=Image.new('RGB',(sum(i.width for i in ims)+10*len(ims),400),'white'); x=0
for i in ims: sh.paste(i,(x,0)); x+=i.width+10
sh.save(S+'/sheet.jpg',quality=85); print('done')
