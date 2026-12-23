import sys; sys.path.insert(0,'/home/claude/matheusdantas-site/tools')
from base import *
OUT='/home/claude/matheusdantas-site/posts/'
W,H,SH=1080,1350,1920
BS='/mnt/skills/examples/canvas-design/canvas-fonts/BigShoulders-Bold.ttf'
HDR=Image.open(OUT+'personal_1.jpg').crop((0,150,1080,275))
TXT='Regra do Instagram que ninguém te conta:\n\nO paciente não marca na primeira vez que te vê.\n\nEle marca quando já te viu tantas vezes que parece que te conhece.\n\nPor isso constância vende mais que post perfeito.'
f=F(INTER,46)
# mede altura para centralizar o bloco (cabeçalho + texto)
tmp=ImageDraw.Draw(Image.new('RGB',(W,H)))
th=draw_rich(tmp,(70,0),TXT,f,W-140,(20,20,20),hlc=(20,20,20),lh=1.42)
top=(H-(125+60+th))//2
im=Image.new('RGB',(W,H),OFF); im.paste(HDR,(0,top)); d=ImageDraw.Draw(im)
draw_rich(d,(70,top+185),TXT,f,W-140,(20,20,20),hlc=(20,20,20),lh=1.42)
im.save(OUT+'constancia_1.jpg',quality=93)
# story de chamada
s=Image.new('RGB',(W,SH),BLACK); d=ImageDraw.Draw(s); d.text((70,140),'@matheusdantasdesigner',font=F(INTER_SB,24),fill=(200,200,200))
fb=F(BS,150); lines=[]
for p in 'O PACIENTE NÃO MARCA NA *PRIMEIRA VEZ.*'.split('\n'): lines+=rich_wrap(d,p,fb,W-140)
step=int(fb.size*1.02); y=860-len(lines)*step//2; sp=d.textlength(' ',font=fb)
for line in lines:
    tw=sum(d.textlength(w,font=fb) for w,_ in line)+sp*(len(line)-1); x=(W-tw)/2
    for w,h in line: d.text((x,y),w,font=fb,fill=YEL if h else (255,255,255)); x+=d.textlength(w,font=fb)+sp
    y+=step
f2=F(INTER,36); t='Post novo no feed. Comenta ROTINA lá.'; d.text(((W-d.textlength(t,font=f2))/2,y+50),t,font=f2,fill=(210,210,210))
s.save(OUT+'story_2312.jpg',quality=93)
a=im.resize((320,400)); b=s.resize((225,400)); cs=Image.new('RGB',(555,400),(255,255,255)); cs.paste(a,(0,0)); cs.paste(b,(330,0)); cs.save(sys.argv[1],quality=85); print('ok')
