import sys; sys.path.insert(0,'/home/claude/matheusdantas-site/tools')
from base import *
OUT='/home/claude/matheusdantas-site/posts/'
W,SH=1080,1920
BS='/mnt/skills/examples/canvas-design/canvas-fonts/BigShoulders-Bold.ttf'
def center_rich(d,cy,text,font,maxw,fill=(255,255,255),hl=YEL,lh=1.02):
    lines=[]
    for p in text.split('\n'): lines+=rich_wrap(d,p,font,maxw)
    step=int(font.size*lh); y=cy-len(lines)*step//2; sp=d.textlength(' ',font=font)
    for line in lines:
        tw=sum(d.textlength(w,font=font) for w,_ in line)+sp*(len(line)-1); x=(W-tw)/2
        for w,h in line: d.text((x,y),w,font=font,fill=hl if h else fill); x+=d.textlength(w,font=font)+sp
        y+=step
    return y
# capa do Reel 16/12 (area segura central para o corte 4:5 do feed)
im=Image.new('RGB',(W,SH),BLACK); d=ImageDraw.Draw(im)
d.text((70,140),'@matheusdantasdesigner',font=F(INTER_SB,26),fill=(170,170,170))
y=center_rich(d,900,'VOCÊ PAGOU ENSAIO, TERNO E DESIGNER.\n*E O PACIENTE FECHA COM O CONCORRENTE.*',F(BS,138),W-140)
f=F(INTER,38); t='o erro que tá no seu perfil, não na sua foto'
d.text(((W-d.textlength(t,font=f))/2,y+50),t,font=f,fill=(210,210,210))
im.save(OUT+'reelperfil_capa.jpg',quality=93)
# folha de contato (capa + recorte 4:5 do grid)
crop=im.crop((0,(SH-1350)//2,W,(SH-1350)//2+1350))
a=im.resize((int(W*400/SH),400)); b=crop.resize((320,400))
cs=Image.new('RGB',(a.width+b.width+10,400),(255,255,255)); cs.paste(a,(0,0)); cs.paste(b,(a.width+10,0))
cs.save(sys.argv[1],quality=85); print('ok')
