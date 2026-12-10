import sys; sys.path.insert(0,'/home/claude/matheusdantas-site/tools')
exec(open('/home/claude/matheusdantas-site/tools/mk2911.py').read().split('# ---------- POST 1')[0].replace("/69b837a2-ced4-5961-8832-fc081687aa0e/","/2c0a8e7a-4eca-56d4-be10-f65d79ab0b18/").replace("['doc_phone','consult','trainer']","['trainer']"))
SH=1920
exec(open('/home/claude/matheusdantas-site/tools/mk2911.py').read().split('# ---------- STORIES 1080x1920')[1].split("story_photo(ph['consult']")[0])
def tw(text,i,n,name,photo=None,fx=.5,fy=.4):
    im=Image.new('RGB',(W,H),OFF); im.paste(HDR,(0,40)); d=ImageDraw.Draw(im)
    if photo is not None:
        f=F(LORA_R,50); y=draw_rich(d,(90,250),text,f,W-180,(20,20,20),hlc=(20,20,20),lh=1.22)+50
        ih=H-y-90; p=rounded(place(photo,W-180,ih,fx,fy),24); im.paste(p,(90,y),p)
    else:
        f=F(LORA_R,60); th=measure(d,text,f,W-180,1.22); draw_rich(d,(90,max(300,(H-th)//2+40)),text,f,W-180,(20,20,20),hlc=(20,20,20),lh=1.22)
    im.save(OUT+name,quality=93)
T=ph['trainer']
TX=[
('O aluno de janeiro decide em dezembro.\n\nSe você é personal e ainda não abriu as vagas do ano novo, lê até o fim.',T),
('Em janeiro todo mundo quer começar.\n\nE todo mundo anuncia: academia com matrícula zero, app com desconto, personal postando "vagas abertas" no mesmo dia.',None),
('Quem chega em janeiro sem lista disputa atenção.\n\nQuem chega com lista só confirma horário.\n\nO que eu faria agora:',None),
('1. Decidir quantas vagas abrir e pra quem.\n\n"Seis vagas para mulheres 35+ que querem voltar a treinar sem dor" vende mais que "vagas abertas".',None),
('2. Mostrar como são as quatro primeiras semanas.\n\nQuem nunca teve personal tem medo do desconhecido, não do preço.',None),
('3. Fechar formato e preço antes de abrir a lista.\n\nQuem entra na lista sem saber disso some quando você manda o valor.',None),
('4. Abrir a lista de espera agora, não em janeiro.\n\nUma palavra-chave nos comentários ou nos stories já coloca a pessoa na lista.',None),
('5. Usar dezembro pra responder as dúvidas de janeiro.\n\nQuanto tempo por dia, casa ou academia, o que fazer nas viagens. Cada dúvida respondida é uma objeção a menos.',None),
('6. Deixar pronta a mensagem de janeiro.\n\nCom o nome da pessoa e o que ela te contou. Mensagem genérica parece disparo. Mensagem lembrada parece cuidado.',None),
('Vaga de janeiro não se enche em janeiro.\n\nSe enche agora.\n\nComenta JANEIRO que eu te mando o modelo de stories, legenda e mensagem pra abrir a sua lista.',None),
]
n=len(TX)
for k,(t,ph_) in enumerate(TX): tw(t,k+1,n,'janeiro_%d.jpg'%(k+1),ph_,.5,(.35 if k==0 else .6))
story_photo(T,.5,.35,'HOJE 12H','Personal: o aluno de janeiro *decide* em dezembro.','O passo a passo pra abrir as vagas do ano novo antes da corrida. Comenta JANEIRO no post.','story_1112.jpg')
from PIL import Image
fs=['janeiro_%d.jpg'%i for i in range(1,11)]+['story_1112.jpg']
th=[Image.open(OUT+f) for f in fs]; th=[t.resize((int(t.width*400/t.height),400)) for t in th]
cs=Image.new('RGB',(sum(t.width for t in th)+10*len(th),400),'white'); x=0
for t in th: cs.paste(t,(x,0)); x+=t.width+10
cs.save(S+'/contact.jpg'); print('ok')
