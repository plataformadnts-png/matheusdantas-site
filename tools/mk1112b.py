import sys; sys.path.insert(0,'/home/claude/matheusdantas-site/tools')
from base import *
from PIL import ImageOps
S='/tmp/claude-0/-home-claude-matheusdantas-site/c3fb9ed2-134f-5682-9d88-ba536e8e1400/scratchpad'; OUT=S+'/out3/'; IG=S+'/ig/'
W,H=1080,1350; WH=(255,255,255); GR=(215,215,215)
HAN='@matheusdantasdesigner'

def handle_c(d,y=H-62,col=(235,235,235)):
    f=F(INTER_SB,24); d.text(((W-d.textlength(HAN,font=f))/2,y),HAN,font=f,fill=col)
def dots(d,i,n=6,y=H-26):
    for k in range(n):
        d.ellipse((W/2-(n*16)/2+k*16,y,W/2-(n*16)/2+k*16+7,y+7),fill=WH if k==i else (150,150,150))

# ---- capa
p=ImageOps.exif_transpose(Image.open(IG+'capa_cafe.jpg')).convert('RGB')   # 1512x2016
bw,bh=p.size; ch=int(bw*1350/1080); top=40
p=p.crop((0,top,bw,top+ch))
# suaviza o quadro da parede (marca) no fundo
box=(int(bw*.65),int(ch*.16),bw,int(ch*.585)); reg=p.crop(box).filter(ImageFilter.GaussianBlur(28)); p.paste(reg,box[:2])
p=p.resize((W,H),Image.LANCZOS).convert('RGBA')
p.alpha_composite(grad(W,H,int(H*.45),int(H*.95),a1=235)); d=ImageDraw.Draw(p)
ft=F(INTER_B,78); title='O que eu assistiria essa semana pra vender mais no Instagram'
th=measure(d,title,ft,W-150,1.08)
y=H-150-th; d.text((70,y-62),'pt. 1',font=F(INTER_SB,40),fill=GR)
draw_rich(d,(70,y),title,ft,W-150,WH,lh=1.08)
handle_c(d,H-90); dots(d,0,y=H-40)
p.convert('RGB').save(OUT+'assistir_1.jpg',quality=93)

# ---- fundo das laminas: foto quente desfocada
bg0=Image.open(S+'/stock/laptop.jpg').convert('RGB')
bg0=bg0.crop((0,0,int(1013*.8),1013)).resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(14))
bg0=Image.blend(bg0,Image.new('RGB',(W,H),(20,12,6)),0.45)

def laptop_slide(n,head,sub,thumb,ovl,name,i):
    im=bg0.copy().convert('RGBA'); im.alpha_composite(grad(W,H,0,520,a0=190,a1=0)); d=ImageDraw.Draw(im)
    y=draw_rich(d,(66,90),f'{n:02d}. '+head,F(INTER_B,70),W-130,WH,lh=1.08)+16
    draw_rich(d,(66,y),sub,F(INTER,34),W-130,GR,lh=1.3)
    # laptop
    sx,sy,sw,sh=110,560,860,484
    d.rounded_rectangle((sx-22,sy-22,sx+sw+22,sy+sh+30),radius=26,fill=(28,28,30),outline=(70,70,72),width=2)
    t=place(thumb,sw,sh,.5,.3).convert('RGBA'); t.alpha_composite(grad(sw,sh,int(sh*.45),sh,a1=235)); dt=ImageDraw.Draw(t)
    if ovl:
        fo=F(INTER_B,40); oh=measure(dt,ovl,fo,sw-60,1.12); draw_rich(dt,(30,sh-oh-58),ovl,fo,sw-60,WH,lh=1.12)
    dt.text((30,sh-46),'Matheus Dantas',font=F(INTER,24),fill=GR)
    im.paste(t.convert('RGB'),(sx,sy))
    bx=sy+sh+30; d.polygon([(sx-110,bx+34),(sx+sw+110,bx+34),(sx+sw+40,bx),(sx-40,bx)],fill=(190,190,195)); d.rectangle((sx-110,bx+34,sx+sw+110,bx+44),fill=(150,150,155))
    d.rounded_rectangle((W/2-90,bx+2,W/2+90,bx+14),radius=6,fill=(160,160,165))
    handle_c(d,H-92); dots(d,i,y=H-40)
    im.convert('RGB').save(OUT+name,quality=93)

T=lambda k:Image.open(IG+k).convert('RGB')
laptop_slide(1,'Pra não desistir antes de dar certo','Se os seus vídeos ainda não viralizaram, isso não é sinal pra desistir',T('T_DgiWCkCiRkz.jpg'),'Seus vídeos ainda não viralizaram? Assiste isso antes de parar','assistir_2.jpg',1)
laptop_slide(2,'Pra entender por que o cliente compra','Você sabe mesmo vender o seu peixe? Os dois tipos de desejo do marketing',T('T_DgSbCoORty1.jpg'),'Você sabe mesmo vender o seu peixe?','assistir_3.jpg',2)
laptop_slide(3,'Pra contar a sua história do jeito certo','Storytelling não é dom. As 6 peças que prendem quem te assiste',T('T_DgKX5P9HYj_.jpg'),None,'assistir_4.jpg',3)
laptop_slide(4,'Pra ninguém pular o seu vídeo','30 ganchos pra vender sem parecer que está vendendo',T('T_DgVGjtWBIwp.jpg'),None,'assistir_5.jpg',4)

# ---- CTA
im=bg0.copy().convert('RGBA'); im.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,120))); d=ImageDraw.Draw(im)
y=draw_rich(d,(66,470),'Salva pra assistir essa semana',F(INTER_B,78),W-130,WH,lh=1.08)+40
y=draw_rich(d,(66,y),'Comenta LISTA que eu te mando o link dos 4 vídeos na sua DM.',F(INTER,40),W-130,GR,lh=1.35)+50
f=F(INTER_B,34); t='Comenta LISTA'; tw=d.textlength(t,font=f); d.rounded_rectangle((66,y,66+tw+70,y+88),radius=44,fill=WH); d.text((101,y+24),t,font=f,fill=BLACK)
handle_c(d,H-92); dots(d,5,y=H-40); im.convert('RGB').save(OUT+'assistir_6.jpg',quality=93)

# story
SH=1920; p=ImageOps.exif_transpose(Image.open(IG+'capa_cafe.jpg')).convert('RGB')
sw_=int(p.height*1080/1920); x0=(p.width-sw_)//2; s=p.crop((max(0,x0),0,max(0,x0)+sw_,p.height))
box=(int(s.width*.66),int(s.height*.17),s.width,int(s.height*.59)); s.paste(s.crop(box).filter(ImageFilter.GaussianBlur(28)),box[:2])
s=s.resize((W,SH),Image.LANCZOS).convert('RGBA'); s.alpha_composite(grad(W,SH,900,1750,a1=235)); d=ImageDraw.Draw(s)
y=draw_rich(d,(70,1420),'Post novo: o que eu assistiria essa semana pra vender mais',F(INTER_B,64),W-140,WH,lh=1.1)+20
d.text((70,y),'Comenta LISTA lá no post.',font=F(INTER,34),fill=GR); s.convert('RGB').save(OUT+'story_assistir.jpg',quality=93)

fs=['assistir_%d.jpg'%i for i in range(1,7)]+['story_assistir.jpg']; ims=[Image.open(OUT+f) for f in fs]; hh=400
tl=[x.resize((int(x.width*hh/x.height),hh)) for x in ims]; cs=Image.new('RGB',(sum(x.width for x in tl)+10*len(tl),hh),(255,255,255)); x=0
for q in tl: cs.paste(q,(x,0)); x+=q.width+10
cs.save(S+'/sheet3.jpg',quality=85); print('ok')
