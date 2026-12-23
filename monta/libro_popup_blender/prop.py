import cairocffi as c,cv2,numpy as np,math,random
random.seed(5);rg=np.random.default_rng(3);P=240
INK=(.13,.09,.07)
def nuovo(w,h):
    s=c.ImageSurface(c.FORMAT_ARGB32,int(w*P),int(h*P));g=c.Context(s);g.scale(P,P);g.set_line_join(c.LINE_JOIN_ROUND);g.set_line_cap(c.LINE_CAP_ROUND);return s,g
def salva(s,n):
    a=np.ndarray((s.get_height(),s.get_width(),4),np.uint8,bytearray(s.get_data())).copy();k=a[...,3:].astype(np.float32)/255;a[...,:3]=np.clip(a[...,:3]/np.maximum(k,.01),0,255);cv2.imwrite(f't/{n}.png',a)
def hx(s):return tuple(int(s[i:i+2],16)/255 for i in(1,3,5))
def f(g,col,lw=.035,ink=INK):
    g.set_source_rgb(*(hx(col) if isinstance(col,str) else col));g.fill_preserve() if lw else g.fill()
    if lw:g.set_source_rgb(*ink);g.set_line_width(lw);g.stroke()
def rr(g,x,y,w,h,r):
    g.new_sub_path();g.arc(x+w-r,y+r,r,-math.pi/2,0);g.arc(x+w-r,y+h-r,r,0,math.pi/2);g.arc(x+r,y+h-r,r,math.pi/2,math.pi);g.arc(x+r,y+r,r,math.pi,1.5*math.pi);g.close_path()
def li(g,pts,lw=.03,col=INK):
    g.set_source_rgb(*(hx(col) if isinstance(col,str) else col));g.set_line_width(lw);g.move_to(*pts[0]);[g.line_to(*p) for p in pts[1:]];g.stroke()
def grana(n,forza=7):
    i=cv2.imread(f't/{n}.png',-1);h,w=i.shape[:2];z=rg.normal(0,1,(h,w)).astype(np.float32);z=cv2.GaussianBlur(z,(0,0),1.2)*2.4+cv2.resize(rg.normal(0,1,(h//40+2,w//40+2)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*.9
    i[...,:3]=np.clip(i[...,:3]+z[...,None]*forza,0,255);cv2.imwrite(f't/{n}.png',i)
W,H=5.4,8.64
# parete ocra con carta da parati, cornicione e zoccolo
s,g=nuovo(W,H);g.rectangle(0,0,W,H);f(g,'#d99a3e',0)
for k in range(18):
    if k%2:g.rectangle(k*.3,0,.3,H);f(g,'#d29035',0)
for y in range(20):
    for x in range(9):
        cx,cy=.3+x*.6,.55+y*.42+(x%2)*.21;g.set_source_rgba(1,.86,.55,.28);g.set_line_width(.022)
        for a in range(4):g.move_to(cx,cy);g.curve_to(cx+.09*math.cos(a*1.57+.5),cy+.09*math.sin(a*1.57+.5),cx+.09*math.cos(a*1.57-.5),cy+.09*math.sin(a*1.57-.5),cx+.11*math.cos(a*1.57),cy+.11*math.sin(a*1.57));g.stroke()
g.rectangle(0,0,W,.42);f(g,'#efe3cb');g.rectangle(0,.3,W,.1);f(g,'#dccaa6')
g.rectangle(0,H-2.5,W,2.5);f(g,'#2f6b5e')
for k in range(7):rr(g,.1+k*.76,H-2.2,.62,1.6,.03);f(g,'#397a6c')
g.rectangle(0,H-2.62,W,.16);f(g,'#efe3cb');g.rectangle(0,H-.42,W,.42);f(g,'#efe3cb')
salva(s,'parete');grana('parete',5)
# impronta chiara del quadro (carta piu chiara)
# pavimento in legno
s,g=nuovo(W,H);y=0
for k in range(9):
    x=k*.6;yy=-random.random()*2
    while yy<H:
        L=1.6+random.random()*1.8;b=.9+random.random()*.18;q=hx('#b8743a');g.rectangle(x,yy,.6,L);f(g,tuple(min(1,v*b) for v in q),.02,(.3,.16,.08))
        for _ in range(5):
            u=x+.06+random.random()*.48;v=yy+random.random()*L*.6;g.set_source_rgba(.35,.18,.08,.35);g.set_line_width(.012);g.move_to(u,v);g.curve_to(u+.03,v+.3,u-.03,v+.5,u,v+.5+random.random()*.5);g.stroke()
        yy+=L
# tappeto
rr(g,.75,2.6,3.9,3.9,.12);f(g,'#8f2f2b');rr(g,.92,2.77,3.56,3.56,.08);f(g,'#b9443a',.03,hx('#f0cf86'));rr(g,1.2,3.05,3.0,3.0,.06);f(g,'#7d2826',.03,hx('#f0cf86'))
for r,k in((1.05,'#d8a13c'),(.75,'#b9443a'),(.4,'#f0cf86')):
    g.move_to(2.7+r,4.55);[g.line_to(2.7+r*math.cos(a*math.pi/2),4.55+r*math.sin(a*math.pi/2)) for a in(1,2,3)];g.close_path();f(g,k,.025)
salva(s,'pavimento');grana('pavimento',5)
# quadro
i=cv2.imread('/home/claude/agenti-gemini/libri/delitti_arte/immagini/uscite/027_ritocco_codice_V13/venezia_V13__gemini-3-pro-image.png')
q=i[50:845,1250:2300];q=cv2.resize(q,(int(2.1*P),int(1.59*P)),interpolation=cv2.INTER_AREA);cv2.imwrite('/tmp/pop/q.png',q)
QW,QH=2.6,2.09
s,g=nuovo(QW,QH);rr(g,.03,.03,QW-.06,QH-.06,.05);f(g,'#c98f2a',.045);rr(g,.1,.1,QW-.2,QH-.2,.03);f(g,'#f0c453',.02);rr(g,.17,.17,QW-.34,QH-.34,.02);f(g,'#b77c22',.03)
for x,y in((.13,.13),(QW-.13,.13),(.13,QH-.13),(QW-.13,QH-.13)):g.arc(x,y,.11,0,7);f(g,'#f7d778',.025)
salva(s,'quadro');z=cv2.imread('t/quadro.png',-1);y0,x0=int(.25*P),int(.25*P);z[y0:y0+q.shape[0],x0:x0+q.shape[1],:3]=q;cv2.rectangle(z,(x0,y0),(x0+q.shape[1],y0+q.shape[0]),(18,23,33,255),6);cv2.imwrite('t/quadro.png',z)
# finestra: vano con notte, e due ante
FW,FH=1.35,2.0
s,g=nuovo(FW,FH);g.rectangle(.02,.02,FW-.04,FH-.04);f(g,'#efe3cb',.04);g.rectangle(.13,.13,FW-.26,FH-.26);f(g,'#141f45',.03)
g.arc(.85,.55,.2,0,7);f(g,'#fbeeb8',0);g.arc(.93,.5,.17,0,7);f(g,'#141f45',0)
for _ in range(16):g.arc(.2+random.random()*.95,.2+random.random()*1.1,.012,0,7);f(g,'#fff4cf',0)
for x,w,h in((.13,.3,.5),(.43,.22,.75),(.65,.3,.42),(.95,.27,.6)):
    g.rectangle(x,FH-.13-h,w,h);f(g,'#0b1230',0)
    for a in range(2):
        for b in range(2):
            if random.random()<.6:g.rectangle(x+.05+a*.11,FH-.06-h+b*.14,.05,.07);f(g,'#ffcf5e',0)
salva(s,'vano')
for n in('anta',):
    s,g=nuovo(.56,1.76);g.rectangle(.015,.015,.53,1.73);f(g,'#e9dcc0',.03)
    for y in(.09,.9):g.rectangle(.09,y,.38,.74);f(g,'#8fb8c9',.025);li(g,[(.14,y+.3),(.36,y+.08)],.03,'#d8ecf2');li(g,[(.16,y+.44),(.42,y+.18)],.02,'#d8ecf2')
    salva(s,n)
# gancio con targhetta e chiave
s,g=nuovo(.7,.5);rr(g,.03,.03,.64,.3,.05);f(g,'#7a4a26',.03);g.arc(.35,.2,.055,0,7);f(g,'#e8bd4b',.025);g.set_source_rgb(*INK);salva(s,'gancio')
s,g=nuovo(.62,1.35)
g.set_line_width(.17);g.set_source_rgb(*INK);g.arc(.31,.3,.19,0,7);g.stroke();g.set_line_width(.105);g.set_source_rgb(*hx('#f2c238'));g.arc(.31,.3,.19,0,7);g.stroke()
g.rectangle(.25,.48,.12,.78);f(g,'#f2c238',.032);g.rectangle(.37,.98,.18,.1);f(g,'#f2c238',.032);g.rectangle(.37,1.14,.14,.1);f(g,'#f2c238',.032);g.rectangle(.21,.52,.2,.07);f(g,'#d79a1e',.028);g.rectangle(.27,.62,.08,.6);f(g,'#f2c238',0)
salva(s,'chiave')
# sgabello con piatto, panino
s,g=nuovo(1.5,1.62)
for a,b in((.33,.16),(1.17,1.34)):
    g.move_to(a-.06,.42);g.line_to(a+.06,.42);g.line_to(b+.06,1.58);g.line_to(b-.06,1.58);g.close_path();f(g,'#8a4f28')
rr(g,.24,1.05,1.02,.1,.03);f(g,'#8a4f28');rr(g,.1,.28,1.3,.17,.07);f(g,'#a9632f',.04)
g.save();g.translate(.75,.24);g.scale(.52,.075);g.arc(0,0,1,0,7);g.restore();f(g,'#f6f3ea',.03);g.save();g.translate(.75,.225);g.scale(.34,.04);g.arc(0,0,1,0,7);g.restore();f(g,'#dfe6e4',0)
salva(s,'sgabello')
s,g=nuovo(1.0,.66)
rr(g,.08,.42,.84,.19,.08);f(g,'#d99a4a',.035)
g.move_to(.04,.42);x=.04
while x<.95:g.curve_to(x+.03,.53,x+.09,.53,x+.115,.42);x+=.115
g.line_to(.96,.36);g.line_to(.04,.36);g.close_path();f(g,'#6fae3d',.03)
g.rectangle(.09,.3,.82,.08);f(g,'#e05a45',.028);g.move_to(.07,.3);g.line_to(.93,.3);g.line_to(.8,.4);g.line_to(.66,.3);g.close_path();f(g,'#ffd24a',.028)
g.move_to(.07,.3);g.curve_to(.07,.0,.93,.0,.93,.3);g.close_path();f(g,'#e5a552',.035)
for x,y in((.3,.17),(.45,.12),(.6,.16),(.72,.21),(.4,.22)):g.save();g.translate(x,y);g.rotate(.5);g.scale(.03,.015);g.arc(0,0,1,0,7);g.restore();f(g,'#fff1cf',0)
salva(s,'panino')
# pianta
s,g=nuovo(1.3,2.0)
for a in(-1.15,-.75,-.35,0,.35,.75,1.15):
    L=1.25-abs(a)*.28;x=.65+math.sin(a)*L*.62;y=1.4-math.cos(a)*L;n=(math.cos(a)*.13,math.sin(a)*.13);m=((.65+x)/2,(1.4+y)/2);g.move_to(.65,1.42);g.curve_to(m[0]-n[0],m[1]-n[1],m[0]-n[0],m[1]-n[1],x,y);g.curve_to(m[0]+n[0],m[1]+n[1],m[0]+n[0],m[1]+n[1],.65,1.42);f(g,'#3f8f4f' if int(a*20)%2 else '#54a75c',.03);li(g,[(.65,1.38),((.65+x*2)/3,(1.4+y*2)/3)],.015,'#245c33')
g.move_to(.3,1.36);g.line_to(1.0,1.36);g.line_to(.9,1.96);g.line_to(.4,1.96);g.close_path();f(g,'#c8623a',.035);rr(g,.25,1.3,.8,.16,.04);f(g,'#d9744a',.035);salva(s,'pianta')
for n in('quadro','sgabello','pianta','panino'):grana(n,3)
L=[];
for n in('parete','pavimento','quadro','vano','anta','gancio','chiave','sgabello','panino','pianta'):
    p=cv2.imread(f't/{n}.png',-1).astype(np.float32);a=p[...,3:]/255;z=(p[...,:3]*a+np.array([120,120,120.])*(1-a)).astype(np.uint8);k=min(1,700/z.shape[0]);z=cv2.resize(z,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);o=np.full((700,z.shape[1]+8,3),120,np.uint8);o[:z.shape[0],:z.shape[1]]=z;L.append(o)
cv2.imwrite('g2.jpg',np.hstack(L))
