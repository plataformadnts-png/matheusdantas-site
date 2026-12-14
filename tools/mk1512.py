import sys; sys.path.insert(0,'/home/claude/matheusdantas-site/tools')
from base import *
P='/home/claude/matheusdantas-site/posts/'
W,H=1080,1350; N=6
HDR=Image.open(P+'personal_1.jpg').crop((0,150,1080,275))
src=lambda k: Image.open(P+'insta_src%d.png'%k).convert('RGB')
def tw(text,i,photo=None,fs=44,fy=.4):
    im=Image.new('RGB',(W,H),OFF); im.paste(HDR,(0,40)); d=ImageDraw.Draw(im)
    y=draw_rich(d,(70,220),text,F(INTER,fs),W-140,(20,20,20),hlc=(20,20,20),lh=1.42)+40
    if photo is not None:
        p=rounded(place(photo,W-140,H-y-110,.5,fy),28); im.paste(p,(70,y),p)
    pagenum(d,i,N); im.save(P+'insta_%d.jpg'%i,quality=93); return im
S=[tw('O Instagram mudou de novo.\n\nE quase ninguém percebeu essas 5 coisas.',1,src(1),50),
tw('1. O story ganhou botão de arrependimento.\n\nPostou o horário errado da agenda e só viu depois de 200 visualizações? Agora dá pra editar o story por até 15 minutos, sem perder as visualizações.',2,src(2),40),
tw('2. Avatar de IA sem rótulo virou fantasma.\n\nVídeo realista feito com IA sem o rótulo de IA para de ser recomendado pra quem não te segue.\n\nO robô pode até gravar por você. Mas tem que se apresentar.',3,src(3),40),
tw('3. Copiou seu Reel? Agora o Instagram vai atrás.\n\nA Proteção de conteúdo procura cópias dos seus vídeos originais no Instagram e no Facebook. Fica em Ferramentas profissionais, pra quem for elegível.\n\nAquele perfil que posta o seu vídeo sem crédito vai ter trabalho.',4),
tw('4. O Edits chegou ao computador. Grátis, só no Mac por enquanto.\n\n5. O carrossel vai ter legenda em cada lâmina, liberando aos poucos.\n\nOu seja: acabou a desculpa pra não postar.',5,src(4),40)]
im=Image.new('RGB',(W,H),BLACK); d=ImageDraw.Draw(im); handle(d,(130,130,130))
y=draw_rich(d,(70,400),'Qual dessas você *não* sabia?',F(LORA_B,72),W-140,(255,255,255),lh=1.15)+40
y=draw_rich(d,(70,y),'Eu te mando o passo a passo pra ativar cada uma, direto na DM.',F(LORA_R,36),W-140,(205,205,205),lh=1.45)+50
f=F(INTER_B,32); t='Comenta ATUALIZA'; w=d.textlength(t,font=f); d.rounded_rectangle((70,y,70+w+60,y+84),radius=42,fill=YEL); d.text((100,y+23),t,font=f,fill=BLACK)
draw_rich(d,(70,y+130),'E manda pra aquele colega que ainda posta story com erro de digitação.',F(INTER,30),W-140,(170,170,170),lh=1.4)
d.text((70,H-150),'Fontes: ChatPlace e Metricool, dez/2026.',font=F(INTER,22),fill=(120,120,120))
pagenum(d,6,N,(130,130,130)); im.save(P+'insta_6.jpg',quality=93); S.append(im)
# story 1080x1920
st=Image.new('RGB',(W,1920),OFF); st.paste(HDR,(0,180)); d=ImageDraw.Draw(st)
y=draw_rich(d,(70,360),'O Instagram mudou de novo.\n\nE quase ninguém percebeu essas 5 coisas.',F(INTER,54),W-140,(20,20,20),hlc=(20,20,20),lh=1.4)+50
p=rounded(place(src(1),W-140,760,.5,.4),28); st.paste(p,(70,y),p); y+=800
f=F(INTER_B,34); t='Post novo no feed'; w=d.textlength(t,font=f); d.rounded_rectangle((70,y,70+w+64,y+88),radius=44,fill=BLACK); d.text((102,y+24),t,font=f,fill=(255,255,255))
st.save(P+'story_1512.jpg',quality=93); S.append(st)
tl=[x.resize((int(x.width*400/x.height),400)) for x in S]; cs=Image.new('RGB',(sum(t.width+10 for t in tl),400),(255,255,255)); x=0
for q in tl: cs.paste(q,(x,0)); x+=q.width+10
cs.save(sys.argv[1],quality=85); print('ok')
