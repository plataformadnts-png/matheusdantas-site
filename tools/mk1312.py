import sys; sys.path.insert(0,'/home/claude/matheusdantas-site/tools')
from base import *
P='/home/claude/matheusdantas-site/posts/'
W,H=1080,1350; N=7
HDR=Image.open(P+'personal_1.jpg').crop((0,150,1080,275))
ph=Image.open(P+'poatan_src.png').convert('RGB')
def tw(text,i,photo=None,fs=46):
    im=Image.new('RGB',(W,H),OFF); im.paste(HDR,(0,40)); d=ImageDraw.Draw(im)
    y=draw_rich(d,(70,220),text,F(INTER,fs),W-140,(20,20,20),hlc=(20,20,20),lh=1.42)+40
    if photo is not None:
        p=rounded(place(photo,W-140,H-y-110,.5,.35),28); im.paste(p,(70,y),p)
    pagenum(d,i,N); im.save(P+'poatan_%d.jpg'%i,quality=93); return im
S=[tw('O Poatan acabou de vencer e falou uma coisa que todo brasileiro que empreende precisa ouvir:\n\nse o brasileiro puder criticar outro brasileiro, ele critica.',1,ph,42),
tw('O cara tá lá representando o Brasil.\n\nSe ganha, é herói. Se perde uma vez, não é mais nada.\n\nEsquecem a vitória, a jornada, os anos de treino. Sobra só a derrota.\n\nE ele falou da falta de apoio que vem dos próprios brasileiros.',2),
tw('No mercado é igual.\n\nAqui você tem que suar a camisa, seja qual for a área. Todo dia dando o seu sangue.\n\nE se errar uma vez, é criticado e descartado por aquilo.\n\nO mercado no Brasil é sangrento.',3),
tw('Eu tenho cliente nos Estados Unidos, e não é a mesma coisa.\n\nNa minha experiência, lá se trabalha sem o sangue nos olhos que a gente tem aqui.\n\nA disputa por trabalho é outra. Aqui a gente precisa do trabalho de um jeito que lá pouca gente precisa.',4),
tw('O empresário luta todos os dias e, mesmo assim, é julgado.\n\nExiste empresário ruim? Existe.\n\nMas a maioria está dando o sangue pra construir uma empresa justa, que traga oportunidade pra outras pessoas.',5),
tw('É muito difícil ser brasileiro e construir algo.\n\nVocê vira alvo de crítica o tempo todo. E da sua própria nação.\n\nPor isso eu faço das palavras do Poatan as minhas.',6)]
im=Image.new('RGB',(W,H),BLACK); d=ImageDraw.Draw(im); handle(d,(130,130,130))
y=draw_rich(d,(70,400),'Antes de criticar, *apoie* quem está construindo aqui.',F(LORA_B,68),W-140,(255,255,255),lh=1.15)+40
y=draw_rich(d,(70,y),'Se você também está dando o sangue pra construir algo no Brasil, deixa a sua marca nos comentários.',F(LORA_R,36),W-140,(205,205,205),lh=1.45)+50
f=F(INTER_B,32); t='Comenta BRASIL'; w=d.textlength(t,font=f); d.rounded_rectangle((70,y,70+w+60,y+84),radius=42,fill=YEL); d.text((100,y+23),t,font=f,fill=BLACK)
draw_rich(d,(70,y+130),'E manda pra um empreendedor que precisa ler isso hoje.',F(INTER,30),W-140,(170,170,170),lh=1.4)
pagenum(d,7,N,(130,130,130)); im.save(P+'poatan_7.jpg',quality=93); S.append(im)
tl=[x.resize((240,300)) for x in S]; cs=Image.new('RGB',(250*N,300),(255,255,255))
for k,q in enumerate(tl): cs.paste(q,(k*250,0))
cs.save(sys.argv[1],quality=85); print('ok')
