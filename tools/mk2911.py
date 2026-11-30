import sys; sys.path.insert(0,'/home/claude/tweet')
from base import *
S='/tmp/claude-0/-home-claude-matheusdantas-site/69b837a2-ced4-5961-8832-fc081687aa0e/scratchpad'
OUT=S+'/out/'; import os; os.makedirs(OUT,exist_ok=True)
W,H=1080,1350
ph={k:Image.open(f'{S}/stock/{k}.jpg').convert('RGB') for k in ['doc_phone','consult','trainer']}
HDR=Image.open('/home/claude/matheusdantas-site/posts/personal_1.jpg').crop((0,150,1080,275))

def dark_cover(photo,fx,fy,tag,title,sub,i,n,name,h=H,photo_h=None):
    im=Image.new('RGB',(W,h),BLACK); p=place(photo,W,photo_h or int(h*.72),fx,fy); im.paste(p,(0,0))
    im=im.convert('RGBA'); im.alpha_composite(grad(W,h,int(h*.25),int(h*.68)),(0,0)); im.alpha_composite(grad(W,160,0,160,a0=170,a1=0)); d=ImageDraw.Draw(im)
    handle(d,(200,200,200)); ft=F(LORA_B,62); fs=F(INTER,26)
    th=measure(d,title,ft,W-140,1.12); sh=measure(d,sub,fs,W-140,1.4)
    y=h-120-sh-th-30-(70 if tag else 0)
    if tag: y=pill(d,(70,y),tag)+28
    y=draw_rich(d,(70,y),title,ft,W-140,(255,255,255),lh=1.12)+22
    draw_rich(d,(70,y),sub,fs,W-140,(200,200,200),lh=1.4)
    if n: pagenum(d,i,n,(170,170,170),H=h)
    im.convert('RGB').save(OUT+name,quality=93)

def light_step(num,label,title,body,note,i,n,name):
    im=Image.new('RGB',(W,H),OFF); d=ImageDraw.Draw(im); handle(d)
    d.text((66,120),str(num),font=F(LORA_B,230),fill=YEL_D)
    y=430; d.text((70,y),label.upper(),font=F(INTER_B,22),fill=YEL_D); y+=50
    y=draw_rich(d,(70,y),title,F(LORA_B,56),W-140,BLACK,hlc=YEL_D,lh=1.15)+30
    d.line((70,y,170,y),fill=BLACK,width=3); y+=40
    y=draw_rich(d,(70,y),body,F(LORA_R,34),W-140,(60,60,60),hlc=YEL_D,lh=1.45)+40
    if note:
        f=F(INTER,26); nh=measure(d,note,f,W-200,1.4)
        by=max(y,H-140-nh-56); d.rounded_rectangle((70,by,W-70,by+nh+56),radius=16,fill=(232,229,220))
        draw_rich(d,(100,by+28),note,f,W-200,BLACK,hlc=YEL_D,lh=1.4)
    pagenum(d,i,n); im.save(OUT+name,quality=93)

def dark_text(title,body,i,n,name,cta=None,h=H,extra=None):
    im=Image.new('RGB',(W,h),BLACK); d=ImageDraw.Draw(im); handle(d,(130,130,130))
    ft=F(LORA_B,64); fb=F(LORA_R,34)
    tot=measure(d,title,ft,W-140,1.15)+40+measure(d,body,fb,W-140,1.45)+(140 if cta else 0)
    y=(h-tot)//2-(40 if extra else 0)
    y=draw_rich(d,(70,y),title,ft,W-140,(255,255,255),lh=1.15)+40
    y=draw_rich(d,(70,y),body,fb,W-140,(205,205,205),lh=1.45)+50
    if cta:
        f=F(INTER_B,30); tw=d.textlength(cta,font=f)
        d.rounded_rectangle((70,y,70+tw+60,y+80),radius=40,fill=YEL); d.text((100,y+22),cta,font=f,fill=BLACK)
    if n: pagenum(d,i,n,(130,130,130),H=h)
    return im,d

def tweet(text,photo,fx,fy,i,n,name):
    im=Image.new('RGB',(W,H),OFF); im.paste(HDR,(0,40)); d=ImageDraw.Draw(im)
    y=draw_rich(d,(70,220),text,F(INTER,42),W-140,(20,20,20),hlc=(20,20,20),lh=1.42)+40
    ih=H-y-110; p=rounded(place(photo,W-140,ih,fx,fy),28); im.paste(p,(70,y),p)
    pagenum(d,i,n); im.save(OUT+name,quality=93)

# ---------- POST 1 (8h) tweet médico
tweet('Médico com 12 anos de formação, título de especialista e consultório impecável… e uma bio que diz só "Amo cuidar de pessoas".',ph['doc_phone'],.45,.4,1,2,'biomeme_1.jpg')
im,d=dark_text('O paciente decide em segundos se você é o *especialista* que ele procura.','A bio é onde ele confere. Se ela não diz quem você atende e como marcar, ele volta pro feed e marca com quem disse.',2,2,'x',cta='Comenta BIO')
im.save(OUT+'biomeme_2.jpg',quality=93)

# ---------- POST 2 (12h) carrossel bio CFM
n=7
dark_cover(ph['consult'],.5,.3,'CONSULTÓRIO NO INSTAGRAM','Sua bio tem 150 caracteres pra provar que você é o *especialista certo.*','O que colocar, em que ordem, dentro da Resolução CFM nº 2.336/2023. Pra médicos de emagrecimento e saúde hormonal.',1,n,'biocfm_1.jpg')
light_step(1,'Passo 1 · O que a regra pede','Nome, CRM e, se for especialista, o *RQE.*','Antes de qualquer estética, a identificação. A Resolução CFM nº 2.336/2023 pede que o médico se identifique nas redes com nome e CRM, e com o RQE quando anunciar especialidade.','Sem RQE, não se apresente como especialista. Nem na bio, nem no destaque.',2,n,'biocfm_2.jpg')
light_step(2,'Passo 2 · Pra quem','Diga quem você atende, não só o que você *estudou.*','"Endocrinologista" informa. "Emagrecimento e saúde hormonal para mulheres a partir dos 40" faz a pessoa certa parar de rolar o feed.','Objetivo: o paciente se *reconhecer* na primeira linha.',3,n,'biocfm_3.jpg')
light_step(3,'Passo 3 · Como é o primeiro passo','Mostre onde, como e de que jeito se *marca.*','Cidade, presencial ou online e o caminho pra agendar. A regra atual também permite divulgar valor da consulta e formas de pagamento, se fizer sentido pra você.','Paciente com dúvida sobre como marcar não pergunta. Ele *some.*',4,n,'biocfm_4.jpg')
light_step(4,'Passo 4 · Prova sem promessa','Autoridade é o que você é, não o que você *garante.*','Título, tempo de atuação, onde se formou, onde atende. Nada de número na balança, nada de resultado garantido e nenhum nome comercial de remédio: isso é vedado.','Quem promete atrai o paciente que compara *preço.*',5,n,'biocfm_5.jpg')
light_step(5,'Passo 5 · Um link só','Um link que leva a uma página feita pra *agendar.*','Árvore com oito botões espalha a decisão. Uma página com quem você é, como funciona a consulta e um botão de agendar organiza o caminho do paciente.','Bio + destaques + página: as três falando a *mesma* língua.',6,n,'biocfm_6.jpg')
# slide 7: CTA com mockup de bio
im=Image.new('RGB',(W,H),BLACK); d=ImageDraw.Draw(im); handle(d,(130,130,130))
d.text((70,120),'COMO FICA (PERFIL FICTÍCIO)',font=F(INTER_B,22),fill=YEL)
cx,cy,cw,ch=70,170,W-140,560
d.rounded_rectangle((cx,cy,cx+cw,cy+ch),radius=28,fill=(255,255,255))
d.ellipse((cx+40,cy+40,cx+180,cy+180),fill=(232,229,220)); fi=F(LORA_B,56); t='HP'
d.text((cx+110-d.textlength(t,font=fi)/2,cy+75),t,font=fi,fill=YEL_D)
for k,(a,b) in enumerate([('128','posts'),('4.210','seguidores'),('310','seguindo')]):
    x=cx+250+k*190; d.text((x,cy+70),a,font=F(INTER_B,34),fill=BLACK); d.text((x,cy+115),b,font=F(INTER,22),fill=(90,90,90))
y=cy+215; d.text((cx+40,y),'Dra. Helena Prado · Médica',font=F(INTER_B,28),fill=BLACK); y+=44
for line in ['Endocrinologia | CRM-SP 000000 | RQE 00000','Emagrecimento e saúde hormonal para mulheres 40+','Consultas em São Paulo e online','Agende sua avaliação pelo link']:
    d.text((cx+40,y),line,font=F(INTER,26),fill=(30,30,30)); y+=40
d.text((cx+40,y+4),'helenaprado.com.br/agendar',font=F(INTER_SB,26),fill=(0,55,107))
y=cy+ch+80
y=draw_rich(d,(70,y),'Quer a sua nesse padrão, com a *página* junto?',F(LORA_B,54),W-140,(255,255,255),lh=1.15)+30
y=draw_rich(d,(70,y),'Comenta BIO que eu te mando o modelo de bio e de página pra consultório de emagrecimento e hormônio.',F(LORA_R,32),W-140,(205,205,205),lh=1.45)
pagenum(d,7,n,(130,130,130)); im.save(OUT+'biocfm_7.jpg',quality=93)

# ---------- POST 3 (18h) o que eu faria - personal
n=7
dark_cover(ph['trainer'],.55,.3,'O QUE EU FARIA NO SEU LUGAR','Personal com 2 mil seguidores e agenda com *buraco:* o que eu faria amanhã.','5 mudanças de marca e perfil, na ordem em que eu faria. Caso genérico, sem expor ninguém.',1,n,'personal5_1.jpg')
light_step(1,'Mudança 1 · Quem você atende','Trocava "personal trainer" por *quem eu atendo.*','Quem procura "personal" acha mil. Quem lê "treino para mulheres 35+ que querem voltar sem dor" se vê descrito e chama.','Nicho não diminui a agenda. Diminui a *concorrência.*',2,n,'personal5_2.jpg')
light_step(2,'Mudança 2 · O que posta','Parava de postar só *exercício.*','Exercício o aluno acha no YouTube. Eu postaria o que acontece em volta: como é a avaliação, como monto o plano, como acompanho quem viaja.','Execução todo mundo mostra. *Método* é o que te diferencia.',3,n,'personal5_3.jpg')
light_step(3,'Mudança 3 · Prova','Mostrava o *processo*, não só o shape.','Bastidor da primeira aula, a planilha de evolução, o áudio de feedback de um aluno (com autorização). É isso que prova que você tem um jeito próprio.',None,4,n,'personal5_4.jpg')
light_step(4,'Mudança 4 · Porta de entrada','Criava uma oferta *menor* pra quem ainda não fecha.','Uma avaliação completa, um plano de 4 semanas ou um desafio em grupo. Quem não está pronto pro mensal entra por aí e sobe depois.','É a escada de ofertas aplicada ao treino.',5,n,'personal5_5.jpg')
light_step(5,'Mudança 5 · A cara da marca','Arrumava a *identidade* antes de subir o preço.','Logo, cores, capas de destaque e uma página de vendas no link. Profissional que parece improvisado vira, sem querer, o mais barato da lista.',None,6,n,'personal5_6.jpg')
im,d=dark_text('Quer que eu olhe o *seu* perfil assim?','Comenta PERSONAL que eu te mando o checklist do perfil de treinador que fecha aluno.',7,n,'x',cta='Comenta PERSONAL')
im.save(OUT+'personal5_7.jpg',quality=93)

# ---------- STORIES 1080x1920
SH=1920
def story_photo(photo,fx,fy,tag,title,sub,name):
    im=Image.new('RGB',(W,SH),BLACK); p=place(photo,W,1300,fx,fy); im.paste(p,(0,0))
    im=im.convert('RGBA'); im.alpha_composite(grad(W,SH,500,1250)); im.alpha_composite(grad(W,260,0,260,a0=170,a1=0)); d=ImageDraw.Draw(im)
    d.text((70,140),'@matheusdantasdesigner',font=F(INTER_SB,24),fill=(220,220,220))
    ft=F(LORA_B,70); fs=F(INTER,30)
    y=1180; y=pill(d,(70,y),tag,size=24)+34
    y=draw_rich(d,(70,y),title,ft,W-140,(255,255,255),lh=1.14)+30
    draw_rich(d,(70,y),sub,fs,W-140,(200,200,200),lh=1.4)
    im.convert('RGB').save(OUT+name,quality=93)
story_photo(ph['consult'],.5,.3,'DOMINGO DE PRODUÇÃO','Médico de emagrecimento e hormônio: *12h* sai o passo a passo da bio que agenda.','Dentro da Resolução CFM nº 2.336/2023. Ativa o sininho no meu perfil.','story_2911_1.jpg')
im=Image.new('RGB',(W,SH),OFF); d=ImageDraw.Draw(im); im.paste(HDR,(0,300)); d=ImageDraw.Draw(im)
draw_rich(d,(70,500),'Pergunta sincera pra quem é médico, nutri ou personal:\n\nA primeira linha da sua bio diz *quem* você atende?',F(INTER,52),W-140,(20,20,20),hlc=(176,134,0),lh=1.35)

im.save(OUT+'story_2911_2.jpg',quality=93)
story_photo(ph['trainer'],.55,.3,'HOJE 18H','Personal: o que eu faria no seu lugar com *2 mil* seguidores.','5 mudanças de marca e perfil, na ordem. Comenta PERSONAL no post.','story_2911_3.jpg')
print('done')
