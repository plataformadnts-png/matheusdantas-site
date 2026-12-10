import sys; sys.path.insert(0,'/home/claude/matheusdantas-site/tools')
from base import *
S='/tmp/claude-0/-home-claude-matheusdantas-site/c3fb9ed2-134f-5682-9d88-ba536e8e1400/scratchpad'
OUT=S+'/out/'; import os; os.makedirs(OUT,exist_ok=True)
W,H=1080,1350
ph={k:Image.open(f'{S}/stock/{k}.jpg').convert('RGB') for k in ['nutri']}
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

# ---------- POST 10/12 (12h) opinião forte - nutricionistas
n=6; P=ph['nutri']
dark_cover(P,.5,.3,'OPINIÃO FORTE','Nutricionista que atende *todo mundo* não é lembrada por ninguém.','Por que se posicionar enche mais a agenda do que "atender de tudo". Pra nutricionistas que querem chegar em 2027 com marca.',1,n,'nicho_1.jpg')
light_step(1,'O problema','Quem é pra todo mundo compete por *preço.*','Se o seu perfil diz "nutrição clínica, esportiva, materno-infantil e emagrecimento", o paciente não sabe por que escolher você. Sem diferença clara, ele compara a única coisa que entende: o valor da consulta.','Generalista vira opção. Especialista vira *indicação.*',2,n,'nicho_2.jpg')
light_step(2,'A troca','Escolha um *problema,* não só um público.','"Mulheres" é amplo demais. "Mulheres que já tentaram dieta várias vezes e querem um acompanhamento que caiba na rotina" faz a pessoa certa se reconhecer na hora.','Quem se reconhece não pergunta preço primeiro. Pergunta *como começa.*',3,n,'nicho_3.jpg')
light_step(3,'O efeito','Seu conteúdo inteiro ganha *endereço.*','Com um problema escolhido, você para de pensar no que postar. Toda dúvida, objeção e bastidor daquele paciente vira pauta. E quem chega pelo Reels entende em segundos se você é pra ele.','Bio, destaques e feed falando a *mesma* língua.',4,n,'nicho_4.jpg')
light_step(4,'O medo','Posicionar não é *recusar* paciente.','Você continua atendendo quem chega por indicação. O que muda é quem você chama no Instagram. A porta fica aberta; só a placa da frente fica mais clara.','Nicho não diminui a agenda. Diminui a *concorrência.*',5,n,'nicho_5.jpg')
im,d=dark_text('Quer descobrir *o seu* posicionamento?','Comenta NICHO que eu te mando as 5 perguntas que eu uso pra definir o posicionamento de marcas de saúde.',6,n,'x',cta='Comenta NICHO')
im.save(OUT+'nicho_6.jpg',quality=93)

# ---------- STORY 1080x1920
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
story_photo(P,.5,.3,'NO FEED AGORA','Nutri: atender *todo mundo* está te deixando invisível.','Post novo no perfil. Comenta NICHO lá que eu te mando as 5 perguntas.','story_1012.jpg')
# contact sheet
fs=['nicho_%d.jpg'%i for i in range(1,7)]+['story_1012.jpg']
ims=[Image.open(OUT+f) for f in fs]; hh=400
th=[im.resize((int(im.width*hh/im.height),hh)) for im in ims]
cs=Image.new('RGB',(sum(t.width for t in th)+10*len(th),hh),(255,255,255)); x=0
for t in th: cs.paste(t,(x,0)); x+=t.width+10
cs.save(S+'/sheet.jpg',quality=85); print('done')
