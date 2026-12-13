import sys; sys.path.insert(0,'/home/claude/matheusdantas-site/tools')
from base import *
P='/home/claude/matheusdantas-site/posts/'
W,H=1080,1350
HDR=Image.open(P+'personal_1.jpg').crop((0,150,1080,275))
ph=Image.open(P+'poatan_src.png').convert('RGB')
def tw(text,name,i,n,photo=None):
    im=Image.new('RGB',(W,H),OFF); im.paste(HDR,(0,40)); d=ImageDraw.Draw(im)
    y=draw_rich(d,(70,220),text,F(INTER,42 if photo else 46),W-140,(20,20,20),hlc=(20,20,20),lh=1.42)+40
    if photo is not None:
        p=rounded(place(photo,W-140,H-y-110,.5,.35),28); im.paste(p,(70,y),p)
    pagenum(d,i,n); im.save(P+name,quality=93); return im
a=tw('O Poatan falou depois da luta: se o brasileiro puder criticar outro brasileiro, ele critica.\n\nPerdeu uma vez e esquecem a jornada inteira.','poatan_1.jpg',1,2,ph)
b=tw('No mercado é igual.\n\nAqui o empresário sua a camisa todo dia e, no primeiro erro, é julgado e descartado. Tenho cliente nos Estados Unidos e lá não é assim.\n\nExiste empresário ruim? Existe. Mas a maioria dá o sangue pra construir algo justo e gerar oportunidade.\n\nFaço das palavras dele as minhas.','poatan_2.jpg',2,2)
ims=[a,b]; tl=[x.resize((320,400)) for x in ims]
cs=Image.new('RGB',(650,400),(255,255,255)); cs.paste(tl[0],(0,0)); cs.paste(tl[1],(330,0)); cs.save(sys.argv[1],quality=85); print('ok')
