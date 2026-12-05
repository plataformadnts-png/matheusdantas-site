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

FS=F(LORA_R,60)
def tw(text,i,n,name,photo=None):
    im=Image.new('RGB',(W,H),OFF); im.paste(HDR,(0,40)); d=ImageDraw.Draw(im)
    if photo is not None:
        y=draw_rich(d,(90,300),text,FS,W-180,(20,20,20),hlc=(20,20,20),lh=1.22)+70
        im.paste(place(photo,W-180,int((W-180)*.56),.5,.4),(90,y))
    else:
        th=measure(d,text,FS,W-180,1.22); draw_rich(d,(90,max(300,(H-th)//2+40)),text,FS,W-180,(20,20,20),hlc=(20,20,20),lh=1.22)
    im.save(OUT+name,quality=93)
T=[
'7 coisas que impedem seu consultório de ter agenda cheia pelo Instagram.',
'Você posta toda semana, tem seguidor novo, recebe elogio nos comentários.\n\nMas, quando olha a agenda, os horários continuam vagos.\n\nExistem gargalos que estão travando o seu perfil.',
'1. Sua bio não diz quem você atende.\n\n"Médica | Amo cuidar de pessoas" não faz ninguém parar.\n\nO paciente precisa se reconhecer na primeira linha.',
'2. O direct fica sem resposta.\n\nA pessoa pergunta, espera dois dias e marca com quem respondeu primeiro.\n\nA consulta morre no silêncio da caixa de mensagens.',
'3. Você só posta conteúdo técnico.\n\nO paciente aprende com você, mas não descobre como é ser atendido por você.\n\nInformação ele acha em qualquer lugar.',
'4. Sua identidade parece improvisada.\n\nCada post com uma fonte, uma cor, um template.\n\nO paciente não sabe explicar, mas sente que parece mais barato.',
'5. Ninguém vê o seu processo.\n\nComo é a primeira consulta, quanto tempo dura, como é o acompanhamento.\n\nQuem não enxerga o caminho tem medo de começar.',
'6. A consulta é apresentada só pelo preço.\n\nSem explicar o que está incluído, o paciente compara a única coisa que entende.\n\nE a conversa vira pedido de desconto.',
'7. Nenhum post diz o próximo passo.\n\nO paciente salva, pensa "um dia eu marco" e esquece.\n\nTodo post precisa de uma porta.',
'Mais seguidor não resolve gargalo.\n\nAntes de investir em tráfego, arrume o caminho que o paciente percorre até agendar.\n\nComenta AGENDA que eu te mando o checklist dos 7 pontos.',
]
n=len(T)
for k,t in enumerate(T): tw(t,k+1,n,'agenda_%d.jpg'%(k+1),ph['medphone'] if k==0 else None)
from PIL import Image as I
th=[I.open(OUT+'agenda_%d.jpg'%i).resize((240,300)) for i in range(1,n+1)]
sh=I.new('RGB',(250*5,610),'white')
for k,t in enumerate(th): sh.paste(t,((k%5)*250,(k//5)*310))
sh.save(S+'/sheet4.jpg'); print('ok')
