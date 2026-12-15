# Carrossel MUSE (referência @erickcastilio.ia, texto adaptado) 15/12
import sys, math; sys.path.insert(0,'/home/claude/matheusdantas-site/tools')
from base import *
P='/home/claude/matheusdantas-site/posts/'; UP='/root/.claude/uploads/d8dee47d-2997-5836-aec5-445ae88a5fed/'
W,H=1080,1350
FD='/usr/share/fonts/opentype/inter/'
TB=FD+'InterDisplay-ExtraBold.otf'; TR=FD+'Inter-Regular.otf'; TM=FD+'Inter-Medium.otf'; TBo=FD+'Inter-Bold.otf'
YL=(247,199,27); GOLD=(184,122,10)

def tw_(d,s,f,tr): return sum(d.textlength(c,font=f)+tr for c in s)-tr if s else 0
def rich(d,xy,text,f,maxw,col,hl,lh=1.12,tr=0,draw=True):
    # *palavra* = destaque; [X] = destaque também
    toks=[]; 
    for part in text.split(' '):
        h=part.startswith('*') or part.startswith('[')
        toks.append((part.replace('*',''),h if not part.endswith('*') or part.startswith('*') else True))
    # tratar destaque multi-palavra com *...*
    out=[]; on=False
    for part in text.split(' '):
        s=part
        if s.startswith('*') or s.startswith('['): on=True; s=s.lstrip('*')
        if s.endswith('*') or s.rstrip('.,?').endswith(']'): out.append((s.rstrip('*'),True)); on=False; continue
        out.append((s,on))
    x0,y=xy; sp=d.textlength(' ',font=f)+tr; lines=[[]]; w=0
    for s,h in out:
        ww=tw_(d,s,f,tr)
        if lines[-1] and w+sp+ww>maxw: lines.append([]); w=0
        lines[-1].append((s,h,ww)); w+=(sp if w else 0)+ww
    asc=f.size
    for ln in lines:
        x=x0
        for s,h,ww in ln:
            if draw:
                cx=x
                for c in s:
                    d.text((cx,y),c,font=f,fill=hl if h else col); cx+=d.textlength(c,font=f)+tr
            x+=ww+sp
        y+=int(asc*lh)
    return y

def icon(kind,bg,fg,size=150):
    t=Image.new('RGBA',(size+60,size+60),(0,0,0,0)); d=ImageDraw.Draw(t)
    sh=Image.new('RGBA',t.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((34,40,34+size,40+size),radius=36,fill=(0,0,0,110))
    sh=sh.filter(ImageFilter.GaussianBlur(12)); t.alpha_composite(sh)
    d.rounded_rectangle((30,30,30+size,30+size),radius=36,fill=bg)
    c=30+size/2; s=size
    if kind=='busca':
        d.ellipse((c-30,c-34,c+18,c+14),outline=fg,width=9); d.line((c+12,c+8,c+34,c+30),fill=fg,width=11)
    elif kind=='barras':
        for i,hh in enumerate([22,40,58]):
            x=c-32+i*26; d.rounded_rectangle((x,c+28-hh,x+14,c+28),radius=6,fill=fg)
    elif kind=='alta':
        pts=[(c-36,c+22),(c-12,c-2),(c+6,c+12),(c+34,c-22)]; d.line(pts,fill=fg,width=10,joint='curve')
        d.polygon([(c+38,c-30),(c+16,c-26),(c+36,c-6)],fill=fg)
    elif kind=='roteiro':
        d.rounded_rectangle((c-28,c-36,c+28,c+36),radius=8,outline=fg,width=8)
        for k in range(3): d.line((c-14,c-16+k*16,c+14,c-16+k*16),fill=fg,width=7)
    elif kind=='link':
        d.rounded_rectangle((c-40,c-14,c+2,c+14),radius=14,outline=fg,width=9); d.rounded_rectangle((c-2,c-14,c+40,c+14),radius=14,outline=fg,width=9)
    return t.rotate(-6,resample=Image.BICUBIC,expand=False)

def slide(n,dark,title,body,cmd,ic,i,N=7):
    if dark:
        im=Image.new('RGBA',(W,H),(10,10,10,255))
        g=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(g).ellipse((620,-380,1500,420),fill=(150,95,0,150))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(160)))
        tc,bc,hl,boxbg,boxln,cc=(255,255,255),(205,205,205),YL,(26,26,26),(60,60,60),(225,225,225)
        icb,icf=(255,255,255),YL
    else:
        im=Image.new('RGBA',(W,H),(250,250,250,255))
        g=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(g).ellipse((500,-300,1500,500),fill=(205,205,208,200))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(170)))
        tc,bc,hl,boxbg,boxln,cc=(12,12,12),(40,40,40),GOLD,(255,255,255),(20,20,20),(30,30,30)
        icb,icf=(12,12,12),(255,255,255)
    d=ImageDraw.Draw(im)
    d.text((70,46),'@matheusdantasdesigner',font=F(TM,22),fill=(130,130,130))
    d.rounded_rectangle((70,120,182,232),radius=22,fill=YL); fn=F(TBo,64); wn=d.textlength(str(n),font=fn); d.text((126-wn/2,134),str(n),font=fn,fill=(12,12,12))
    t=icon(ic,icb,icf); im.alpha_composite(t,(W-70-t.width+30,92))
    y=rich(d,(70,300),title,F(TB,84),W-140,tc,hl,lh=1.08,tr=-3)+40
    y=rich(d,(70,y),body,F(TR,40),W-150,bc,bc,lh=1.38,tr=-.5)+60
    fc=F(TR,32); ch=rich(d,(0,0),cmd,fc,W-260,cc,hl,lh=1.38,draw=False)
    bh=ch+150; by=max(y,1180-bh)
    d.rounded_rectangle((70,by,W-70,by+bh),radius=30,fill=boxbg,outline=boxln,width=2 if dark else 3)
    d.ellipse((102,by+42,114,by+54),fill=YL); d.text((126,by+32),'COMANDO PRA TESTAR NO MUSE',font=F(TBo,24),fill=YL if dark else GOLD)
    rich(d,(102,by+82),cmd,fc,W-260,cc,hl,lh=1.38)
    bx,byy=W-130,by+bh-72; d.ellipse((bx-26,byy-26,bx+26,byy+26),fill=YL)
    d.line((bx,byy+13,bx,byy-13),fill=(12,12,12),width=5); d.line((bx-11,byy-2,bx,byy-14,bx+11,byy-2),fill=(12,12,12),width=5)
    d.text((W-130,H-70),'%02d/%02d'%(i,N),font=F(TM,22),fill=(130,130,130))
    im.convert('RGB').save(P+'muse_%d.jpg'%i,quality=94); return im.convert('RGB')

S=[]
cv=Image.open(UP+'e8faf4a5-image.png').convert('RGB').resize((W,H),Image.LANCZOS); cv.save(P+'muse_1.jpg',quality=95); S.append(cv)
S.append(slide(1,True,'Pesquisa o que *já dá certo* no seu nicho','Ele abre o navegador, pesquisa e te devolve ideias de post baseadas no que está funcionando. Você só escolhe as boas.','Pesquise na internet os conteúdos que mais deram certo para [SUA ESPECIALIDADE] nos últimos 30 dias e me dê 20 ideias de post inspiradas neles.','busca',2))
S.append(slide(2,False,'Lê o seu perfil e mostra *o que funciona*','Com o acesso à sua conta liberado, ele resume o que está indo bem e te dá recomendações pro próximo post.','Analise meus últimos 30 posts, separe por formato e me mostre quais ganchos e CTAs tiveram melhor resultado.','barras',3))
S.append(slide(3,True,'Te mostra o que está *em alta* antes de todo mundo','Pergunta o que o seu público está falando agora e entra na conversa no tempo certo, sem ficar caçando trend.','Quais assuntos estão em alta agora entre pacientes de [SUA ESPECIALIDADE]? Me diga como falar de cada um sem prometer resultado.','alta',4))
S.append(slide(4,False,'Escreve o *roteiro* do seu Reel','Você manda a ideia. Ele devolve gancho, roteiro de 30 segundos e legenda no seu jeito de falar.','Escreva um roteiro de Reel de 30 segundos sobre [TEMA], com gancho no primeiro segundo e CTA pra comentar [PALAVRA].','roteiro',5))
S.append(slide(5,True,'Conecta com o Trello e os *seus apps*','Pelo Zapier, ele conversa com mais de 10 mil apps. E no Brasil já fala com você em português, até pelo WhatsApp.','Pegue as 20 ideias aprovadas e crie um card no Trello para cada uma, com data de postagem e formato.','link',6))
# CTA amarelo
im=Image.new('RGB',(W,H),(245,205,60)); d=ImageDraw.Draw(im)
d.text((70,46),'@matheusdantasdesigner',font=F(TM,22),fill=(90,70,0))
f=F(TB,96); t='Comenta MUSE'; w=tw_(d,t,f,-3); x0=(W-w)/2
d.rounded_rectangle((x0-70,440,x0+w+70,600),radius=80,fill=(12,12,12)); rich(d,(x0,462),t,f,2000,YL,YL,tr=-3)
fb=F(TB,92)
for k,l in enumerate(['e te envio os 5','comandos pela DM']):
    ww=tw_(d,l,fb,-3); rich(d,((W-ww)/2,660+k*104),l,fb,2000,(12,12,12),(12,12,12),tr=-3)
fs=F(TR,26)
for k,l in enumerate(['O Muse chegou ao Brasil em 03/12, em português.','Fontes: Meta, Zapier e Social Media Today.']):
    ww=d.textlength(l,font=fs); d.text(((W-ww)/2,1150+k*40),l,font=fs,fill=(90,70,0))
d.text((W-130,H-70),'07/07',font=F(TM,22),fill=(90,70,0))
im.save(P+'muse_7.jpg',quality=94); S.append(im)
# story
st=Image.new('RGB',(W,1920),(10,10,10)); c2=cv.resize((960,1200),Image.LANCZOS); st.paste(c2,(60,250))
d=ImageDraw.Draw(st); f=F(TB,46); t='Post novo no feed'; w=tw_(d,t,f,-1)
d.rounded_rectangle(((W-w)/2-50,1520,(W+w)/2+50,1620),radius=50,fill=YL); rich(d,((W-w)/2,1543),t,f,2000,(12,12,12),(12,12,12),tr=-1)
d.text((70,150),'@matheusdantasdesigner',font=F(TM,28),fill=(170,170,170))
st.save(P+'story_muse.jpg',quality=93); S.append(st)
tl=[x.resize((int(x.width*400/x.height),400)) for x in S]; cs=Image.new('RGB',(sum(t.width+10 for t in tl),400),(255,255,255)); x=0
for q in tl: cs.paste(q,(x,0)); x+=q.width+10
cs.save(sys.argv[1],quality=85); print('ok')
