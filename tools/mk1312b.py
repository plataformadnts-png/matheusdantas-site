import sys; sys.path.insert(0,'/home/claude/matheusdantas-site/tools')
from base import *
P='/home/claude/matheusdantas-site/posts/'
W,H=1080,1350
HDR=Image.open(P+'personal_1.jpg').crop((0,150,1080,275))
T='Quando eu trabalhava na gráfica, meu sonho era trabalhar de casa.\n\nA maior reviravolta de quem vive do online é ver que trabalhar de casa não é descanso. É trabalhar o dobro pra ninguém perceber.\n\nPra você também foi assim?'
im=Image.new('RGB',(W,H),OFF); d=ImageDraw.Draw(im); f=F(INTER,58)
h=measure(d,T,f,W-150,lh=1.32); top=(H-(125+50+h))//2
im.paste(HDR,(0,top)); draw_rich(d,(75,top+175),T,f,W-150,(20,20,20),hlc=(20,20,20),lh=1.32)
im.save(P+'reviravolta.jpg',quality=93); im.resize((320,400)).save(sys.argv[1],quality=85); print(h)
