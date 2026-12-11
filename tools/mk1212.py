import sys; sys.path.insert(0,'/home/claude/matheusdantas-site/tools')
from base import *
import os,subprocess
S='/tmp/claude-0/-home-claude-matheusdantas-site/c3fb9ed2-134f-5682-9d88-ba536e8e1400/scratchpad'
OUT=S+'/out2/'; IG=S+'/ig/'
W,H=1080,1350; RED=(225,38,28)
BS='/mnt/skills/examples/canvas-design/canvas-fonts/BigShoulders-Bold.ttf'
HDR=Image.open('/home/claude/matheusdantas-site/posts/personal_1.jpg').crop((0,150,1080,275))
th={k:Image.open(IG+f).convert('RGB') for k,f in [('kg','Dgr5XxMIcB1.jpg'),('cat','nDgvNVizxYCP.jpg'),('plano','nDgs6mI9BkXv.jpg'),('top','nDgfjSLZJZ3x.jpg')]}
AV=Image.open(IG+'navatar.jpg').convert('RGB')

def center_rich(d,cy,text,font,maxw,fill=(255,255,255),hl=RED,lh=1.02,Wd=W):
    lines=[]
    for p in text.split('\n'): lines+=rich_wrap(d,p,font,maxw)
    step=int(font.size*lh); y=cy-len(lines)*step//2; sp=d.textlength(' ',font=font)
    for line in lines:
        tw=sum(d.textlength(w,font=font) for w,_ in line)+sp*(len(line)-1); x=(Wd-tw)/2
        for w,h in line: d.text((x,y),w,font=font,fill=hl if h else fill); x+=d.textlength(w,font=font)+sp
        y+=step
    return y

def cover_slide(name):
    im=Image.new('RGB',(W,H),BLACK); d=ImageDraw.Draw(im)
    y=center_rich(d,610,'4 VÍDEOS PRA O SEU PERFIL *VENDER* DE VEZ',F(BS,170),W-140)
    f=F(INTER,34); t='assista isso ainda hoje'; d.text(((W-d.textlength(t,font=f))/2,y+40),t,font=f,fill=(200,200,200))
    im.save(OUT+name,quality=93)

def video_slide(img,fy,big,title,meta,i,name):
    im=Image.new('RGB',(W,H),BLACK); d=ImageDraw.Draw(im)
    tw,thh=1000,562; p=place(img,tw,thh,.5,fy).convert('RGBA')
    p.alpha_composite(grad(tw,thh,int(thh*.35),thh,a1=230)); dp=ImageDraw.Draw(p)
    fb=F(BS,92); lines=[]
    for l in rich_wrap(dp,big,fb,tw-80): lines.append(l)
    y=thh-40-len(lines)*int(92*.98); sp=dp.textlength(' ',font=fb)
    for line in lines:
        x=40
        for w,h in line: dp.text((x,y),w,font=fb,fill=RED if h else (255,255,255),stroke_width=2,stroke_fill=BLACK); x+=dp.textlength(w,font=fb)+sp
        y+=int(92*.98)
    dur='0:%02d'%(30+i*7); fd=F(INTER_SB,24); dw=dp.textlength(dur,font=fd)
    dp.rounded_rectangle((tw-dw-40,thh-48,tw-14,thh-12),radius=8,fill=(0,0,0,200)); dp.text((tw-dw-27,thh-45),dur,font=fd,fill=(255,255,255))
    p=rounded(p.convert('RGB'),24); ty=300; im.paste(p,(40,ty),p)
    y=ty+thh+36; a=AV.resize((84,84)); m=Image.new('L',(84,84),0); ImageDraw.Draw(m).ellipse((0,0,84,84),fill=255); im.paste(a,(40,y),m)
    y2=draw_rich(d,(150,y-4),title,F(INTER_SB,40),W-200,(240,240,240),lh=1.25)
    d.text((150,y2+6),meta,font=F(INTER,28),fill=(150,150,150))
    d.text((W-70,y),'⋮',font=F(INTER_B,40),fill=(200,200,200))
    for k in range(6):
        c=(255,255,255) if k==i else (110,110,110); d.ellipse((W/2-60+k*22,H-70,W/2-60+k*22+10,H-60),fill=c)
    im.save(OUT+name,quality=93)

def cta_slide(name,h=H,dots=True):
    im=Image.new('RGB',(W,h),BLACK); d=ImageDraw.Draw(im); cy=h//2
    center_rich(d,cy-150,'QUER ASSISTIR OS 4 VÍDEOS?',F(BS,96),W-120)
    f=F(BS,130); t='COMENTE VENDER'; tw=d.textlength(t,font=f)
    d.rectangle(((W-tw)/2-40,cy-40,(W+tw)/2+40,cy+130),fill=RED); d.text(((W-tw)/2,cy-28),t,font=f,fill=(255,255,255))
    f2=F(INTER,36)
    for k,t in enumerate(['que eu te mando os links','direto na sua DM']): d.text(((W-d.textlength(t,font=f2))/2,cy+170+k*50),t,font=f2,fill=(220,220,220))
    if dots:
        for k in range(6):
            c=(255,255,255) if k==5 else (110,110,110); d.ellipse((W/2-60+k*22,h-70,W/2-60+k*22+10,h-60),fill=c)
    im.save(OUT+name,quality=93); return im

# ---- CARROSSEL 12/12 7h
cover_slide('videos_1.jpg')
M='Matheus Dantas · Reels'
video_slide(th['kg'],.3,'EU TINHA *+100 KG*','Como a minha história virou o que mais vende no meu perfil','Matheus Dantas · 1.988 contas alcançadas',1,'videos_2.jpg')
video_slide(th['cat'],.3,'PARA DE FAZER *CATÁLOGO*','Por que post de "produto e preço" espanta quem ia comprar',M,2,'videos_3.jpg')
video_slide(th['plano'],.3,'PLANO MENSAL É *ARMADILHA*','Como sair do "todo dia 1 começa do zero"',M,3,'videos_4.jpg')
video_slide(th['top'],.3,'ESSE CARA *NÃO* VAI TE CONTRATAR','Quem comenta "top" no seu post e quem realmente compra',M,4,'videos_5.jpg')
cta_slide('videos_6.jpg')

# ---- TWEET 12/12 18h
im=Image.new('RGB',(W,H),OFF); im.paste(HDR,(0,40)); d=ImageDraw.Draw(im)
y=draw_rich(d,(70,220),'Seguidor elogia. Cliente pergunta como funciona.\n\nSe o seu perfil só recebe "top" e "arrasou", você está falando com a pessoa errada.',F(INTER,42),W-140,(20,20,20),hlc=(20,20,20),lh=1.42)+40
p=rounded(place(th['top'],W-140,H-y-110,.5,.3),28); im.paste(p,(70,y),p); pagenum(d,1,2); im.save(OUT+'elogio_1.jpg',quality=93)
im=Image.new('RGB',(W,H),BLACK); d=ImageDraw.Draw(im); handle(d,(130,130,130))
y=draw_rich(d,(70,430),'Conteúdo que vende fala com *quem compra,* não com quem aplaude.',F(LORA_B,64),W-140,(255,255,255),lh=1.15)+40
y=draw_rich(d,(70,y),'Separei 4 vídeos que mostram como fazer isso no perfil de quem é da saúde.',F(LORA_R,34),W-140,(205,205,205),lh=1.45)+50
f=F(INTER_B,30); t='Comenta VENDER'; tw=d.textlength(t,font=f); d.rounded_rectangle((70,y,70+tw+60,y+80),radius=40,fill=YEL); d.text((100,y+22),t,font=f,fill=BLACK)
pagenum(d,2,2,(130,130,130)); im.save(OUT+'elogio_2.jpg',quality=93)

# ---- STORIES
SH=1920
def story(text,name,sub):
    im=Image.new('RGB',(W,SH),BLACK); d=ImageDraw.Draw(im); d.text((70,140),'@matheusdantasdesigner',font=F(INTER_SB,24),fill=(200,200,200))
    y=center_rich(d,860,text,F(BS,150),W-140)
    f=F(INTER,36); d.text(((W-d.textlength(sub,font=f))/2,y+50),sub,font=f,fill=(210,210,210)); im.save(OUT+name,quality=93)
story('SEPAREI 4 VÍDEOS PRA O SEU PERFIL *VENDER*','story_1212.jpg','Post novo no feed. Comenta VENDER lá.')

# ---- VIDEO (Reel) 1080x1920, ~14s
fr=S+'/frames'; os.makedirs(fr,exist_ok=True)
for f_ in os.listdir(fr): os.remove(fr+'/'+f_)
blocks=[(0,2.6,'SEU PERFIL TEM *SEGUIDOR.*'),(2.6,5.2,'MAS NÃO TEM *CLIENTE.*'),(5.2,7.8,'ELOGIO NÃO *PAGA BOLETO.*'),(7.8,10.6,'SEPAREI *4 VÍDEOS* QUE MUDAM ISSO.')]
FPS=30; T=14.5; fb=F(BS,170)
base_cta=cta_slide('_cta.jpg',h=SH,dots=False)
for n in range(int(T*FPS)):
    t=n/FPS
    if t>=10.6:
        k=min(1,(t-10.6)/0.25); im=Image.blend(Image.new('RGB',(W,SH),BLACK),base_cta,k)
    else:
        im=Image.new('RGB',(W,SH),BLACK)
        for a,b,txt in blocks:
            if a<=t<b:
                k=min(1,(t-a)/0.25); lay=Image.new('RGB',(W,SH),BLACK); d=ImageDraw.Draw(lay)
                center_rich(d,SH//2+int((1-k)*60),txt,fb,W-140); im=Image.blend(im,lay,k)
    d=ImageDraw.Draw(im); d.text((70,140),'@matheusdantasdesigner',font=F(INTER_SB,26),fill=(170,170,170))
    im.save(f'{fr}/{n:04d}.jpg',quality=90)
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',fr+'/%04d.jpg','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-shortest','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart',OUT+'reel_vender.mp4'],check=True)
os.remove(OUT+'_cta.jpg')
# contact sheet
fs=['videos_%d.jpg'%i for i in range(1,7)]+['elogio_1.jpg','elogio_2.jpg','story_1212.jpg']
ims=[Image.open(OUT+f) for f in fs]+[Image.open(fr+'/%04d.jpg'%k) for k in (40,200,400)]
hh=400; tl=[x.resize((int(x.width*hh/x.height),hh)) for x in ims]
cs=Image.new('RGB',(sum(x.width for x in tl)+10*len(tl),hh),(255,255,255)); x=0
for q in tl: cs.paste(q,(x,0)); x+=q.width+10
cs.save(S+'/sheet2.jpg',quality=85); print('ok')
