import sys; sys.path.insert(0,'/home/claude/matheusdantas-site/tools')
exec(open('/home/claude/matheusdantas-site/tools/mk2911.py').read().split('# ---------- POST 1')[0].replace("/69b837a2-ced4-5961-8832-fc081687aa0e/","/2c0a8e7a-4eca-56d4-be10-f65d79ab0b18/").replace("['doc_phone','consult','trainer']","['trainer']"))
SH=1920
exec(open('/home/claude/matheusdantas-site/tools/mk2911.py').read().split('# ---------- STORIES 1080x1920')[1].split("story_photo(ph['consult']")[0])
T=ph['trainer']; n=10
dark_cover(T,.5,.35,'AGENDA DE JANEIRO','O aluno de janeiro *decide* em dezembro.','Como abrir as vagas do ano novo antes da corrida das academias. Pra personal trainer.',1,n,'janeiro_1.jpg')
im,d=dark_text('Em janeiro todo mundo quer começar. E todo mundo *anuncia.*','Academia com matrícula zero, app com desconto, personal postando "vagas abertas" no mesmo dia. Quem chega em janeiro sem lista disputa atenção. Quem chega com lista só confirma horário.',2,n,'x')
im.save(OUT+'janeiro_2.jpg',quality=93)
light_step(1,'Passo 1 · Vagas','Decida *quantas* vagas você abre e pra quem.','Número real e perfil definido: "seis vagas para mulheres 35+ que querem voltar a treinar sem dor". Vaga limitada só convence quando é verdade.','Quem fala com todo mundo em janeiro disputa com a *promoção* da academia.',3,n,'janeiro_3.jpg')
light_step(2,'Passo 2 · O primeiro mês','Mostre como são as *quatro* primeiras semanas.','Avaliação, montagem do plano, primeira semana, primeiro ajuste. Quem nunca teve personal tem medo do desconhecido, não do preço.','Processo explicado convence mais que *antes e depois.*',4,n,'janeiro_4.jpg')
light_step(3,'Passo 3 · Formato e preço','Feche o *formato* antes de abrir a lista.','Presencial, online ou híbrido, quantas vezes por semana, quanto custa e como paga. Quem entra na lista sem saber disso some quando você manda o valor.','Lista boa é lista de quem já sabe *o que* está esperando.',5,n,'janeiro_5.jpg')
light_step(4,'Passo 4 · Lista de espera','Abra a *lista* agora, não em janeiro.','Uma palavra-chave nos comentários ou nos stories coloca a pessoa na lista. Em janeiro você chama quem já levantou a mão, em vez de começar do zero.','Lista de espera é agenda que ainda não virou *contrato.*',6,n,'janeiro_6.jpg')
light_step(5,'Passo 5 · Dezembro aquecido','Use dezembro pra responder as *dúvidas* de janeiro.','Quanto tempo por dia, treino em casa ou na academia, o que fazer nas viagens. Cada dúvida respondida hoje é uma objeção a menos na hora de fechar.','Um post por dúvida. Um story por *bastidor.*',7,n,'janeiro_7.jpg')
light_step(6,'Passo 6 · A mensagem pronta','Escreva hoje a mensagem que você vai mandar em *janeiro.*','Nome da pessoa, o que ela te contou quando entrou na lista, as datas de início e um jeito simples de confirmar. Mensagem genérica parece disparo. Mensagem lembrada parece cuidado.',None,8,n,'janeiro_8.jpg')
im,d=dark_text('O calendário que eu *seguiria.*','Até 20/12: lista aberta e conteúdo respondendo dúvidas.\n26 a 30/12: mensagem pra cada pessoa da lista, com as datas.\nPrimeira semana de janeiro: avaliações marcadas antes da corrida começar.',9,n,'x')
im.save(OUT+'janeiro_9.jpg',quality=93)
im,d=dark_text('Quer o roteiro pronto da sua *lista de espera?*','Comenta JANEIRO que eu te mando o modelo de stories, legenda e mensagem pra abrir as vagas do ano novo.',10,n,'x',cta='Comenta JANEIRO')
im.save(OUT+'janeiro_10.jpg',quality=93)
story_photo(T,.5,.35,'HOJE 12H','Personal: o aluno de janeiro *decide* em dezembro.','O passo a passo pra abrir as vagas do ano novo antes da corrida. Comenta JANEIRO no post.','story_1112.jpg')
from PIL import Image
fs=['janeiro_%d.jpg'%i for i in range(1,11)]+['story_1112.jpg']
th=[Image.open(OUT+f) for f in fs]; th=[t.resize((int(t.width*400/t.height),400)) for t in th]
cs=Image.new('RGB',(sum(t.width for t in th)+10*len(th),400),'white'); x=0
for t in th: cs.paste(t,(x,0)); x+=t.width+10
cs.save(S+'/contact.jpg'); print('ok')
