from PIL import Image, ImageDraw, ImageFont, ImageFilter
LORA_B='/mnt/skills/examples/canvas-design/canvas-fonts/Lora-Bold.ttf'
LORA_R='/mnt/skills/examples/canvas-design/canvas-fonts/Lora-Regular.ttf'
INTER='/usr/share/fonts/opentype/inter/Inter-Regular.otf'
INTER_SB='/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
INTER_B='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
BLACK=(11,11,11); YEL=(247,199,27); OFF=(246,245,240); YEL_D=(176,134,0)
def F(p,s): return ImageFont.truetype(p,s)
def cover(img,W,H):
    r=max(W/img.width,H/img.height); im=img.resize((int(img.width*r)+1,int(img.height*r)+1),Image.LANCZOS)
    return im
def place(img,W,H,fx=.5,fy=.5):
    im=cover(img,W,H); x=int((im.width-W)*fx); y=int((im.height-H)*fy); return im.crop((x,y,x+W,y+H))
def grad(W,H,start,end,col=BLACK,a0=0,a1=255):
    g=Image.new('L',(1,H))
    for y in range(H):
        t=0 if y<start else (1 if y>end else (y-start)/(end-start)); g.putpixel((0,y),int(a0+(a1-a0)*t))
    g=g.resize((W,H)); c=Image.new('RGBA',(W,H),col+(255,)); c.putalpha(g); return c
def rich_wrap(d,text,font,maxw):
    """text with *word* highlights -> lines of (word,hl)"""
    words=[]; 
    for tok in text.split(' '):
        hl=tok.startswith('*') or tok.endswith('*') and '*' in tok
        words.append((tok.replace('*',''),('*' in tok)))
    # handle multi-word highlights: *a b* -> mark between
    out=[];on=False
    for tok in text.split(' '):
        s=tok.startswith('*'); e=tok.endswith('*') and len(tok)>1 or tok=='*'
        w=tok.strip('*')
        if s: on=True
        out.append((w,on))
        if e: on=False
    lines=[];cur=[]
    for w,h in out:
        if w=='\n': lines.append(cur);cur=[];continue
        test=' '.join(x for x,_ in cur+[(w,h)])
        if d.textlength(test,font=font)>maxw and cur: lines.append(cur);cur=[(w,h)]
        else: cur.append((w,h))
    if cur: lines.append(cur)
    return lines
def draw_rich(d,xy,text,font,maxw,fill,hlc=YEL,lh=1.18):
    x0,y=xy; sp=d.textlength(' ',font=font)
    for para in text.split('\n'):
        for line in rich_wrap(d,para,font,maxw):
            x=x0
            for w,h in line:
                d.text((x,y),w,font=font,fill=hlc if h else fill); x+=d.textlength(w,font=font)+sp
            y+=int(font.size*lh)
    return y
def measure(d,text,font,maxw,lh=1.18):
    n=sum(len(rich_wrap(d,p,font,maxw)) for p in text.split('\n')); return n*int(font.size*lh)
def handle(d,col=(150,150,150),W=1080):
    d.text((46,40),'@matheusdantasdesigner',font=F(INTER_SB,20),fill=col)
def pagenum(d,i,n,col=(150,150,150),W=1080,H=1350):
    t=f'{i:02d}/{n:02d}'; f=F(INTER,20); d.text((W-46-d.textlength(t,font=f),H-60),t,font=f,fill=col)
def pill(d,xy,text,bg=YEL,fg=BLACK,size=20):
    f=F(INTER_B,size); x,y=xy; w=d.textlength(text,font=f)
    d.rounded_rectangle((x,y,x+w+36,y+size+22),radius=(size+22)//2,fill=bg); d.text((x+18,y+10),text,font=f,fill=fg); return y+size+22
def rounded(img,r):
    m=Image.new('L',img.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,img.width,img.height),radius=r,fill=255)
    o=img.convert('RGBA'); o.putalpha(m); return o
