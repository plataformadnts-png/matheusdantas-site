import sys; sys.path.insert(0,'/home/claude/matheusdantas-site/tools')
from base import *
S='/tmp/claude-0/-home-claude-matheusdantas-site/ec925583-6e7b-556e-881c-d87b6a837e4d/scratchpad'
OUT=S+'/out/'; import os; os.makedirs(OUT,exist_ok=True)
W,H=1080,1350
ph={'eu':Image.open('/home/claude/matheusdantas-site/assets/matheus-contato.webp').convert('RGB')}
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

# ---------- POST 30/12 (8h) pauta de janeiro para profissional de saúde
n=6; P=ph['eu']
dark_cover(P,.5,.3,'SALVA ESSE','Seu janeiro inteiro de posts em *1 carrossel.*','Uma pauta por semana pra médico, nutri e treinador começar 2027 postando com direção, e não no improviso.',1,n,'janeiro_1.jpg')
light_step(1,'Semana 1 · 04 a 10/01','Diga *quem você é* e pra quem você atende.','Post de apresentação fixado no perfil. Um Reel contando por que você escolheu essa área. Uma foto real do seu consultório ou do seu dia.','Janeiro tem gente nova chegando no perfil. Ela precisa entender *em 3 segundos.*',2,n,'janeiro_2.jpg')
light_step(2,'Semana 2 · 11 a 17/01','Responda o que *já te perguntam.*','Pega as 3 perguntas que mais chegam no direct e transforma cada uma num post. Mais um carrossel de mito e verdade da sua área, sem prometer resultado.','A dúvida do seu paciente é a *melhor pauta* que existe.',3,n,'janeiro_3.jpg')
light_step(3,'Semana 3 · 18 a 24/01','Mostre *como funciona* com você.','Um Reel "um dia comigo no consultório". Um carrossel explicando a primeira consulta passo a passo. Um post sobre o que você estudou ou atualizou este mês.','Quem entende o processo *perde o medo* de marcar.',4,n,'janeiro_4.jpg')
light_step(4,'Semana 4 · 25 a 31/01','Agora sim: *convide.*','Um post "pra quem é e pra quem não é o meu acompanhamento". Uma resposta honesta à objeção do preço. Stories com caixinha de perguntas e agenda de fevereiro.','Convite depois de 3 semanas de valor não soa como *venda.* Soa como próximo passo.',5,n,'janeiro_5.jpg')
im,d=dark_text('Quer essa pauta *pronta pra copiar?*','Comenta JANEIRO que eu te mando no direct a lista com todos os posts do mês, já separada por semana.',6,n,'x',cta='Comenta JANEIRO')
im.save(OUT+'janeiro_6.jpg',quality=93)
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
story_photo(P,.5,.3,'NO FEED AGORA','Seu janeiro inteiro de posts em *1 carrossel.*','Post novo no perfil. Salva e comenta JANEIRO lá que eu te mando a lista.','story_3012.jpg')
# contact sheet
fs=['janeiro_%d.jpg'%i for i in range(1,7)]+['story_3012.jpg']
ims=[Image.open(OUT+f) for f in fs]; hh=400
th=[im.resize((int(im.width*hh/im.height),hh)) for im in ims]
cs=Image.new('RGB',(sum(t.width for t in th)+10*len(th),hh),(255,255,255)); x=0
for t in th: cs.paste(t,(x,0)); x+=t.width+10
cs.save(S+'/sheet.jpg',quality=85); print('done')
