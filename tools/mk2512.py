import sys; sys.path.insert(0,'tools')
from base import *
S=Image.new('RGB',(1080,1920),BLACK); d=ImageDraw.Draw(S)
d.text((90,200),'@matheusdantasdesigner',font=F(INTER_SB,26),fill=(170,170,170))
y=pill(d,(90,620),'25 DE DEZEMBRO',size=26)+50
y=draw_rich(d,(90,y),'Hoje o escritório fechou. Hoje é dia de *família.*',F(LORA_B,84),900,OFF,lh=1.16)+50
draw_rich(d,(90,y),'Feliz Natal pra você e pra quem está do seu lado. Amanhã eu volto com conteúdo novo.',F(INTER,36),900,(200,200,200),lh=1.45)
S.save('posts/story_2512.jpg',quality=93)
i=S.resize((225,400)); i.save(sys.argv[1])
