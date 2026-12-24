import sys; sys.path.insert(0,'tools')
from base import *
from PIL import ImageEnhance
src=Image.open('posts/natal_familia_orig.jpg').convert('RGB')
src=ImageEnhance.Brightness(src).enhance(1.06)
def ctext(d,y,t,f,fill,W=1080):
    w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=fill)
# A: foto inteira (mostra o 2027) com faixa escura
A=Image.new('RGB',(1080,1350),BLACK); ph=src.resize((1080,810),Image.LANCZOS); A.paste(ph,(0,300))
d=ImageDraw.Draw(A)
ctext(d,92,'24 DE DEZEMBRO',F(INTER_SB,26),YEL)
ctext(d,140,'Feliz Natal',F(LORA_B,104),OFF)
ctext(d,1160,'Obrigado a cada cliente que confiou',F(LORA_R,36),OFF)
ctext(d,1208,'o seu nome a mim em 2026.',F(LORA_R,36),OFF)
ctext(d,1284,'@matheusdantasdesigner',F(INTER,22),(150,150,150))
A.save('posts/natal_1.jpg',quality=93)
# B: foto em tela cheia, centrada na família
B=place(src,1080,1350,fx=.375).convert('RGBA'); B.alpha_composite(grad(1080,1350,980,1350,a1=215)); B=B.convert('RGB')
d=ImageDraw.Draw(B); ctext(d,1175,'Feliz Natal',F(LORA_B,84),OFF); ctext(d,1284,'@matheusdantasdesigner',F(INTER,22),(200,200,200))
B.save('posts/natal_2.jpg',quality=93)
# Story
S=Image.new('RGB',(1080,1920),BLACK); S.paste(src.resize((1080,810),Image.LANCZOS),(0,560)); d=ImageDraw.Draw(S)
ctext(d,330,'Feliz Natal',F(LORA_B,110),OFF,1080)
ctext(d,1460,'Obrigado por esse ano.',F(LORA_R,44),OFF,1080)
ctext(d,1525,'Que venha 2027.',F(LORA_R,44),YEL,1080)
S.save('posts/story_2412.jpg',quality=93)
# folha de contato
ims=[Image.open(p) for p in ['posts/natal_1.jpg','posts/natal_2.jpg','posts/story_2412.jpg']]
ims=[i.resize((int(i.width*400/i.height),400)) for i in ims]
C=Image.new('RGB',(sum(i.width for i in ims)+40,400),'white'); x=0
for i in ims: C.paste(i,(x,0)); x+=i.width+20
C.save('/tmp/claude-0/-home-claude-matheusdantas-site/c2e089ed-7466-5997-80a7-f1beb8b2fd87/scratchpad/contato.jpg')
