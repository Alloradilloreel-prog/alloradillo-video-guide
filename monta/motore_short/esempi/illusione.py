from com import *
DUR=20.4; AR='#f28c3a'
def cerchi(c,x,y,r,n,R,rr_,a):
    for k in range(n): q=k/n*2*math.pi; c.new_sub_path(); c.arc(x+math.cos(q)*R,y+math.sin(q)*R,rr_,0,7); col(c,'#3d6fc4',a); c.fill()
    c.new_sub_path(); c.arc(x,y,r,0,7); col(c,AR); c.fill_preserve(); st(c,8)
def lettera_(c,s,x,y,p=1): c.save(); c.translate(x,y); c.scale(p,p); c.arc(0,0,58,0,7); col(c,INK); c.fill(); txt(c,s,0,28,78,'#ffe27a'); c.restore()
def conto(c,q): 
    c.new_sub_path(); c.arc(540,1440,50,-math.pi/2,-math.pi/2+2*math.pi*(1-q)); st(c,16,INK)
def freccia(c,x,y,l,ver,a):
    c.move_to(x-l/2,y); c.line_to(x+l/2,y); st(c,20,AR if 0 else INK)
    if a>0:
        for s in(-1,1):
            for d in(-1,1): c.move_to(x+s*l/2,y); c.line_to(x+s*l/2+s*ver*70,y+d*70); col(c,INK,a); c.set_line_width(16); c.set_line_cap(C.LINE_CAP_ROUND); c.stroke()
def draw(c,t,W,H):
    if t<7.2:
        sfondo(c,W,H,'#cfe8ff',t,a=.35); e=t; f=e-4.2; a=1-ease(f/.5); 
        y=lerp(900,900,1); cerchi(c,285,y,86,6,178,76,a); cerchi(c,800,y,86,8,132,34,a)
        lettera_(c,'A',285,1230); lettera_(c,'B',800,1230)
        if e<4.2: titolo(c,['QUALE È','PIÙ GROSSO?'],330,122,back((e+.12)/.25),['#ffffff','#ffe27a']); conto(c,e/4.2)
        else:
            titolo(c,['UGUALI!'],330,150,back(f/.25),['#ffe27a']); q=ease((f-.7)/1.1)
            if q>0:
                x=lerp(800,285,q); c.new_sub_path(); c.arc(x,900,86,0,7); c.set_dash([18,14]); st(c,9,'#d8303a'); c.set_dash([])
    elif t<14.0:
        sfondo(c,W,H,'#d6f2cf',t,a=.35); e=t-7.2; f=e-3.6; a=1-ease(f/.5); freccia(c,540,790,560,1,a); freccia(c,540,1080,560,-1,a); lettera_(c,'A',110,790); lettera_(c,'B',110,1080)
        if e<3.6: titolo(c,['E QUALE È','PIÙ LUNGO?'],330,122,back(e/.25),['#ffffff','#ffe27a']); conto(c,e/3.6)
        else:
            titolo(c,['UGUALI','ANCHE QUESTI'],330,122,back(f/.25),['#ffe27a','#ffffff'])
            for x in(260,820): 
                p=ease((f-.5)/.6); c.move_to(x,700); c.line_to(x,700+480*p); c.set_dash([18,14]); 
                if p>0: st(c,9,'#d8303a')
                c.new_path(); c.set_dash([])
    else:
        sfondo(c,W,H,'#ffd9e2',t,a=.35); e=t-14; f=e-3.2; r1,r2=92,104; c.new_sub_path(); c.arc(270,900,r1,0,7); col(c,AR); c.fill_preserve(); st(c,8); xx=lerp(800,270,ease((f-.5)/.8)) if f>0 else 800
        c.new_sub_path(); c.arc(800,900,r2,0,7); col(c,AR); c.fill_preserve(); st(c,8)
        lettera_(c,'A',270,1230); lettera_(c,'B',800,1230)
        if e<3.2: titolo(c,['ORA LO SAI:','UGUALI, NO?'],330,116,back(e/.25),['#ffffff','#ffe27a']); conto(c,e/3.2)
        else:
            titolo(c,['NO! QUI B','È PIÙ GROSSO'],330,116,back(f/.25),['#ffe27a','#ffffff'])
            if f>.4: c.new_sub_path(); c.arc(xx,900,r2,0,7); c.set_dash([18,14]); st(c,9,'#d8303a'); c.set_dash([])
    firma(c,W,60,130)
eff=[(0,'pop'),(1.2,'tick'),(2.2,'tick'),(3.2,'tick'),(4.2,'ding'),(4.9,'whoosh'),(7.2,'whoosh'),(8.4,'tick'),(9.6,'tick'),(10.8,'ding'),(14,'whoosh'),(15,'tick'),(16.1,'tick'),(17.2,'boing'),(17.7,'whoosh')]
fai('illusione',draw,DUR,eff,'Bossa Sonsa.mp3',10,[.5,5.2,6.5,9,12.5,15,19])
