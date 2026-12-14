import sys; sys.path.insert(0,'/home/claude/matheusdantas-site/tools')
from base import *
S='/tmp/claude-0/-home-claude-matheusdantas-site/d8dee47d-2997-5836-aec5-445ae88a5fed/scratchpad'
OUT=S+'/out/'; import os; os.makedirs(OUT,exist_ok=True)
W,H=1080,1350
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


# ---------- POST 15/12 (8h) carrossel: o que mudou no Instagram
n=6; FT='Fonte: ChatPlace e Metricool, dez/2026.'
im,d=dark_text('O Instagram mudou de novo, e *quase ninguém* percebeu essas 5 coisas.','O que entrou entre novembro e dezembro e o que muda pra quem vende pelo perfil. Arrasta.',1,n,'x')
d.text((70,1180),'ATUALIZAÇÕES · NOV/DEZ 2026',font=F(INTER_B,22),fill=YEL)
im.save(OUT+'insta_1.jpg',quality=93)
light_step(1,'Stories','Errou o story? Agora dá pra *editar.*','Desde 18/11, você pode editar um story por até 15 minutos depois de postar, sem perder as visualizações, curtidas e respostas. Quem viu antes vê a marcação de editado.','Digitou o horário errado da agenda? Corrige em vez de apagar. '+FT,2,n,'insta_2.jpg')
light_step(2,'Inteligência artificial','Vídeo realista de IA sem rótulo *perde alcance.*','Desde 02/12, conteúdo realista feito com IA, como avatar falando por você, precisa do rótulo de IA. Sem ele, o Instagram para de recomendar pra quem ainda não te segue.','Usa avatar ou voz de IA? Marca o rótulo antes de publicar. '+FT,3,n,'insta_3.jpg')
light_step(3,'Proteção','O Instagram agora caça quem *copia* seus vídeos.','Desde 17/11, a Proteção de conteúdo procura cópias dos seus vídeos originais no Instagram e no Facebook. Fica em Ferramentas profissionais e vale pra quem for elegível.','Se o seu Reel viraliza, a cópia não fica mais com o crédito. '+FT,4,n,'insta_4.jpg')
light_step(4,'Edição','O Edits chegou ao *computador.*','Desde 05/11, o editor de vídeo do Instagram tem versão para Mac, de graça. Quem grava no celular e prefere cortar na tela grande ganhou tempo.','Por enquanto só Mac. '+FT,5,n,'insta_5.jpg')
im,d=dark_text('5. Carrossel com *legenda por lâmina.*','O Instagram está liberando legenda própria pra cada lâmina do carrossel. Cada slide pode explicar o que mostra, sem empurrar tudo pra legenda principal.\n\nQuer o passo a passo pra ativar as 5?',6,n,'x',cta='Comenta ATUALIZA')
d.text((70,1350-150),FT,font=F(INTER,22),fill=(130,130,130))
im.save(OUT+'insta_6.jpg',quality=93)

SH=1920
im,d=dark_text('O Instagram mudou de novo, e *quase ninguém* percebeu.','5 mudanças de novembro e dezembro que mexem com quem vende pelo perfil. Post novo no feed.',0,0,'x',cta='Comenta ATUALIZA',h=SH)
d.text((70,150),'NO FEED AGORA',font=F(INTER_B,24),fill=YEL)
im.save(OUT+'story_1512.jpg',quality=93)
fs=['insta_%d.jpg'%i for i in range(1,7)]+['story_1512.jpg']
ims=[Image.open(OUT+f) for f in fs]; hh=400
th=[im.resize((int(im.width*hh/im.height),hh)) for im in ims]
cs=Image.new('RGB',(sum(t.width for t in th)+10*len(th),hh),(255,255,255)); x=0
for t in th: cs.paste(t,(x,0)); x+=t.width+10
cs.save(S+'/sheet.jpg',quality=85); print('done')
