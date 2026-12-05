import sys; sys.path.insert(0,'/home/claude/matheusdantas-site/tools')
from base import *
S='/tmp/claude-0/-home-claude-matheusdantas-site/76230ea3-24c7-5ae1-8b26-728682cac380/scratchpad'
OUT=S+'/out/'; import os; os.makedirs(OUT,exist_ok=True)
W,H=1080,1350
ph={k:Image.open(f'{S}/stock/{k}.jpg').convert('RGB') for k in ['medphone']}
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

# ---------- POST 06/12 · médicos · vazamentos do perfil
n=6
dark_cover(ph['medphone'],.5,.35,'CONSULTÓRIO NO INSTAGRAM','Seu perfil pode estar perdendo pacientes todo dia *sem você perceber.*','4 vazamentos que eu vejo em perfis de médicos de hormônio e emagrecimento. Nenhum se resolve com mais anúncio.',1,n,'vaza_1.jpg')
light_step(1,'Vazamento 1 · A bio','A pessoa chega e não sabe se você atende *o caso dela.*','"Médica | Amo cuidar de pessoas" não diz pra quem é. Quem procura reposição hormonal ou acompanhamento de emagrecimento precisa se reconhecer na primeira linha.','Sem isso, ela volta pro feed e segue *procurando.*',2,n,'vaza_2.jpg')
light_step(2,'Vazamento 2 · O direct','A mensagem chega, mas ninguém responde *a tempo.*','Pergunta no direct respondida dois dias depois é paciente que já marcou com outro. Defina quem responde, em quanto tempo e com que roteiro.','Responder rápido também é *posicionamento.*',3,n,'vaza_3.jpg')
light_step(3,'Vazamento 3 · O caminho','O paciente quer marcar e encontra *oito botões.*','Árvore de links, WhatsApp sem mensagem pronta, site antigo. Cada passo a mais é uma chance de desistir. Um link só, que leve direto pro agendamento.',None,4,n,'vaza_4.jpg')
light_step(4,'Vazamento 4 · O valor','A consulta é apresentada só *pelo preço.*','Se ninguém explica como funciona o acompanhamento, o paciente compara a única coisa que entende. E a conversa vira pedido de desconto.','Antes de investir mais em tráfego, feche os *vazamentos.*',5,n,'vaza_5.jpg')
im,d=dark_text('Quer saber onde o *seu* perfil está vazando?','Comenta VAZAMENTO que eu te mando o checklist dos 4 pontos pra revisar hoje no seu perfil.',6,n,'x',cta='Comenta VAZAMENTO')
im.save(OUT+'vaza_6.jpg',quality=93)
story_photo(ph['medphone'],.5,.35,'AMANHÃ 12H','Médico: seu perfil pode estar *perdendo pacientes* todo dia.','4 vazamentos que nenhum anúncio resolve. Ativa o sininho.','story_0612.jpg')
from PIL import Image as I
fs=['vaza_%d.jpg'%i for i in range(1,7)]+['story_0612.jpg']
th=[I.open(OUT+f) for f in fs]; th=[t.resize((int(t.width*400/t.height),400)) for t in th]
sh=I.new('RGB',(sum(t.width for t in th)+10*len(th),400),'white'); x=0
for t in th: sh.paste(t,(x,0)); x+=t.width+10
sh.save(S+'/sheet2.jpg'); print('ok')
