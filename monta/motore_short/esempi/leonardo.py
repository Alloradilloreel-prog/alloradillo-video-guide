from com import *
# Fatti: ritratto di Lisa Gherardini chiesto dal marito Francesco del Giocondo, iniziato nel 1503 circa; mai consegnato; con Leonardo in Francia fino alla morte, 1519
M=[(0,'1503',None,None),(.0,None,'g','Leo, a che punto è mia moglie? 😊'),(1.6,None,'l','Quasi finita!'),(3.4,'1504',None,None),(3.6,None,'g','Leo? Mia moglie?'),(5.0,None,'l','Domani te la do'),(6.6,'1506',None,None),(6.8,None,'g','LEONARDO.'),(7.9,None,'g','CE L\'HAI TU DA TRE ANNI'),(9.3,None,'l','Le manca solo il sorriso'),(11.2,'1513',None,None),(11.4,None,'g','Almeno una foto???'),(12.7,None,'l','Cos\'è una foto'),(14.4,'1516',None,None),(14.6,None,'l','Mi trasferisco in Francia 🇫🇷'),(15.9,None,'g','E MIA MOGLIE???'),(17.1,None,'l','Viene con me')]
FIN=19.2; DUR=23.6
def emoji(c,k,x,y,s=1.):
    c.save(); c.translate(x,y); c.scale(s,s)
    if k=='fr':
        for i,q in enumerate(('#274b9f','#ffffff','#d8303a')): c.rectangle(-30+i*20,-20,20,40); col(c,q); c.fill()
    else: c.arc(0,0,24,0,7); col(c,'#f7cf4a'); c.fill(); 
    if k=='sm':
        for q in(-1,1): c.arc(q*9,-4,5,math.pi,0); st(c,3.5)
        c.arc(0,2,12,.3,math.pi-.3); st(c,3.5)
    c.restore()
def bolla(c,chi,tx,y,p):
    e=None
    if '😊' in tx: e='sm'; tx=tx.replace(' 😊','')
    if '🇫🇷' in tx: e='fr'; tx=tx.replace(' 🇫🇷','')
    L=wrap(c,tx,50,620,'Inter SemiBold'); font(c,'Inter SemiBold',50); w=max(wid(c,l) for l in L)+76+(62 if e else 0); h=len(L)*62+92
    x=50 if chi=='l' else 945-w; c.save(); ax=x if chi=='l' else x+w; c.translate(ax,y+h); c.scale(p,p); c.translate(-ax,-y-h)
    rr(c,x,y,w,h,34); col(c,'#ffffff' if chi=='l' else '#d5f5c4'); c.fill()
    for i,l in enumerate(L): txt(c,l,x+38,y+66+i*62,50,INK,f='Inter SemiBold',al='l')
    if e: emoji(c,e,x+w-58,y+66+(len(L)-1)*62-17)
    if chi=='g':
        for q in(0,14): c.move_to(x+w-72+q,y+h-26); c.line_to(x+w-62+q,y+h-16); c.line_to(x+w-44+q,y+h-38); st(c,4.5,'#3fa7d6')
    c.restore(); return h+22
def draw(c,t,W,H):
    col(c,'#ece2d3'); c.paint(); col(c,'#dfd2bf')
    for i in range(9):
        for j in range(14): c.new_sub_path(); c.arc(60+i*125+(j%2)*60,360+j*120,7,0,7)
    c.fill()
    vis=[m for m in M if m[0]<=t]; ys=[];y=0
    for m in vis: 
        if m[1]: h=96
        else: 
            L=wrap(c,re.sub(r' [😊🇫🇷]+','',m[3]),50,620,'Inter SemiBold'); h=len(L)*62+114
        ys.append((y,h)); y+=h
    last=vis[-1]; base_=max(0,y-1000); sc=base_
    if len(vis)>1: prev=max(0,y-ys[-1][1]-1000); sc=lerp(prev,base_,ease((t-last[0])/.22))
    c.save(); c.rectangle(0,330,1080,1200); c.clip()
    for m,(yy,h) in zip(vis,ys):
        Y=440+yy-sc
        if Y<150: continue
        if m[1]: font(c,'Inter ExtraBold',46); w=wid(c,m[1])+70; rr(c,497-w/2,Y,w,70,35); col(c,'#c9a35a'); c.fill(); txt(c,m[1],497,Y+51,46)
        else: bolla(c,m[2],m[3],Y,back((t-m[0])/.2) if t-m[0]<.3 and m[0]>0 else 1)
    nx=[m for m in M if m[0]>t and m[2]]
    if nx and nx[0][2]=='l' and nx[0][0]-t<.95 and not any(m[1] for m in M if t<m[0]<nx[0][0]):
        Y=440+y-sc
        rr(c,50,Y,170,80,34); col(c,'#ffffff'); c.fill()
        for q in range(3): c.new_sub_path(); c.arc(95+q*40,Y+40+8*math.sin(t*9-q),10,0,7); col(c,'#7b8b78'); c.fill()
    c.restore()
    col(c,'#2f5a46'); c.rectangle(0,0,1080,360); c.fill()
    # avatar Leonardo: barba e cappello, disegno nostro
    c.save(); c.translate(150,262); c.arc(0,0,72,0,7); col(c,'#d8c7a3'); c.fill(); c.arc(0,0,72,0,7); c.clip()
    c.move_to(-46,-8); c.curve_to(-60,90,60,90,46,-8); c.close_path(); col(c,'#f1efe9'); c.fill(); c.save(); c.scale(1,1.1); c.arc(0,-10,36,0,7); c.restore(); col(c,SK); c.fill(); c.move_to(-34,4); c.curve_to(-30,70,30,70,34,4); c.curve_to(14,20,-14,20,-34,4); col(c,'#f1efe9'); c.fill(); c.move_to(-58,-22); c.curve_to(-50,-76,50,-76,58,-22); c.close_path(); col(c,'#7a2f3a'); c.fill()
    for s in(-1,1): c.arc(s*14,-10,5,0,7); col(c,INK); c.fill()
    c.restore(); txt(c,'Leonardo',250,262,58,al='l'); on='sta scrivendo…' if nx and nx[0][2]=='l' and nx[0][0]-t<.95 else 'online'; txt(c,on,250,312,34,'#cfe6d6',f='Inter',al='l',b=False); firma(c,W,60,120)
    if t<3.3: 
        p=back((t+.12)/.25); c.save(); c.translate(-45,0); titolo(c,['IL MARITO DELLA','GIOCONDA SCRIVE'],1360,82,p,['#ffffff','#ffe27a']); c.restore()
    if t>FIN:
        f=t-FIN; col(c,'#14161f',.86*ease(f/.25)); c.paint(); titolo(c,['STORIA VERA'],620,120,back(f/.25),['#ffe27a'])
        if f>.5: titolo(c,['LEONARDO TENNE','IL RITRATTO CON SÉ','PER 16 ANNI,','FINO ALLA MORTE'],960,84,1)
        if f>1.9: titolo(c,['Il marito non lo ebbe mai.'],1330,60,back((f-1.9)/.25),['#ffe27a'])
eff=[(m[0],'pop' if m[2]=='g' else 'tick') for m in M if m[2] and m[0]>0]+[(m[0],'whoosh') for m in M if m[1] and m[0]>0]+[(FIN,'ding'),(FIN+1.9,'thud')]
fai('leonardo',draw,DUR,eff,'Last Cappuccino in Rio.mp3',6,[.3,2.6,6,8.5,10.8,13.5,18.3,22.5])
