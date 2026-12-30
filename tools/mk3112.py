import sys; sys.path.insert(0,'tools')
from base import *
S=Image.new('RGB',(1080,1920),BLACK); d=ImageDraw.Draw(S)
d.text((90,200),'@matheusdantasdesigner',font=F(INTER_SB,26),fill=(170,170,170))
y=pill(d,(90,620),'31 DE DEZEMBRO',size=26)+50
y=draw_rich(d,(90,y),'Obrigado por ter vindo até aqui em *2026.*',F(LORA_B,84),900,OFF,lh=1.16)+50
draw_rich(d,(90,y),'Hoje é dia de desligar e estar com quem importa. Feliz Ano Novo. A gente se vê amanhã, em 2027.',F(INTER,36),900,(200,200,200),lh=1.45)
S.save('posts/story_3112.jpg',quality=93)
i=S.resize((225,400)); i.save(sys.argv[1])
