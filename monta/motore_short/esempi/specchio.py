from base import *
D='../voci/specchio/'; INK='#17131f'
exec(open('specchio_k.py').read())   # definisce PZ: 9 pezzi in ordine: n1 n2 contessa cameriere collez n3 n4 n5 n6
vo=Voce(PZ,coda=.55); S=vo.seg; G=vo.gruppi()
WALL,GOLD='#1f4d47','#d9a441'
P=[dict(k='contessa',x=225,d='#6d3a86',d2='#52296a',pelle='#f0c9a8',cap='#d9d6df'),dict(k='cameriere',x=540,d='#23232f',d2='#181822',pelle='#e4b48c',cap='#3a2418'),dict(k='collezionista',x=850,d='#a8372f',d2='#842722',pelle='#efbf9c',cap='#efbf9c')]
def quadro(c,x,y,w,h):
    col(c,INK); c.rectangle(x-w/2-5,y-h/2-5,w+10,h+10); c.fill(); col(c,GOLD); c.rectangle(x-w/2,y-h/2,w,h); c.fill(); m=w*.12
    c.save(); c.rectangle(x-w/2+m,y-h/2+m,w-2*m,h-2*m); c.clip(); col(c,'#7db6d8'); c.paint(); col(c,'#f7d36b'); c.arc(x+w*.16,y-h*.1,w*.11,0,7); c.fill(); col(c,'#3d7a52'); c.move_to(x-w/2,y+h*.18); c.curve_to(x-w*.2,y-h*.12,x+w*.1,y+h*.3,x+w/2,y+h*.05); c.line_to(x+w/2,y+h/2); c.line_to(x-w/2,y+h/2); c.fill(); c.restore()
def dorso(c,p):   # riflesso, visto da dietro, origine = centro testa
    k=p['k']; col(c,p['pelle']); c.rectangle(-22,45,44,50); c.fill()
    c.move_to(-120,330); c.curve_to(-125,130,-90,95,-30,88); c.line_to(30,88); c.curve_to(90,95,125,130,120,330); c.close_path(); col(c,'#f2f0ea' if k=='cameriere' else p['d']); c.fill_preserve(); col(c,INK); c.set_line_width(6); c.stroke()
    if k=='cameriere': c.move_to(-68,330); c.line_to(-62,100); c.line_to(62,100); c.line_to(68,330); c.close_path(); col(c,p['d']); c.fill()
    col(c,p['cap'] if k!='collezionista' else p['pelle']); c.arc(0,0,64,0,7); c.fill_preserve(); col(c,INK); c.stroke()
    if k=='contessa': col(c,p['cap']); c.arc(0,-66,34,0,7); c.fill_preserve(); col(c,INK); c.stroke()
    if k=='collezionista': col(c,'#8f8a86'); c.arc(0,14,64,.25,math.pi-.25); c.fill()
    if k=='cameriere':
        quadro(c,0,172,126,94)
        for s in(-1,1): col(c,p['pelle']); c.arc(s*63,190,16,0,7); c.fill_preserve(); col(c,INK); c.set_line_width(4); c.stroke()
def davanti(c,p,t,parla,sosp=0):
    k=p['k']; b=math.sin(t*1.9+p['x'])*3; c.save(); c.translate(p['x'],590+b)
    col(c,p['pelle']); c.rectangle(-26,60,52,60); c.fill()
    # corpo
    if k=='contessa':
        c.move_to(-70,130); c.curve_to(-120,150,-105,260,-70,300); c.curve_to(-150,420,-165,520,-165,620); c.line_to(165,620); c.curve_to(165,520,150,420,70,300); c.curve_to(105,260,120,150,70,130); c.curve_to(30,165,-30,165,-70,130); c.close_path()
    else:
        for q in(-1,1):
            c.save(); c.translate(q*52,612); c.scale(1.5,.62); c.arc(q*8,0,34,math.pi,0); c.restore(); c.close_path(); col(c,'#120f18'); c.fill()
        c.move_to(-96,330); c.line_to(-88,604); c.line_to(-14,604); c.line_to(0,430); c.line_to(14,604); c.line_to(88,604); c.line_to(96,330); c.close_path(); col(c,'#34303f' if k=='cameriere' else '#4a3b35'); c.fill_preserve(); col(c,INK); c.set_line_width(8); c.stroke()
        c.move_to(-112,400); c.line_to(-128,220); c.curve_to(-128,140,-90,122,-36,112); c.line_to(36,112); c.curve_to(90,122,128,140,128,220); c.line_to(112,400); c.close_path()
    col(c,'#f2f0ea' if k=='cameriere' else p['d']); c.fill_preserve(); col(c,INK); c.set_line_width(8); c.stroke()
    if k=='cameriere':
        for s in(-1,1): c.move_to(s*68,402); c.line_to(s*72,125); c.line_to(s*34,114); c.line_to(0,250); c.line_to(0,426); c.close_path(); col(c,p['d']); c.fill()
        for s in(-1,1): c.move_to(0,132); c.line_to(s*38,112); c.line_to(s*38,152); c.close_path(); col(c,'#d8303a'); c.fill_preserve(); col(c,INK); c.set_line_width(4); c.stroke()
        for yy in(275,320,365): col(c,GOLD); c.arc(0,yy,7,0,7); c.fill()
        col(c,INK); c.set_line_width(6)
        for s in(-1,1): c.move_to(s*92,235); c.curve_to(s*104,300,s*96,340,s*70,362); c.stroke()
    if k=='collezionista':
        c.move_to(-36,112); c.line_to(0,300); c.line_to(36,112); c.close_path(); col(c,'#f2f0ea'); c.fill(); c.move_to(-12,122); c.line_to(12,122); c.line_to(18,240); c.line_to(0,270); c.line_to(-18,240); c.close_path(); col(c,'#2b4b7d'); c.fill()
        for s in(-1,1): c.move_to(s*36,112); c.line_to(s*76,190); c.line_to(0,310); c.close_path(); col(c,p['d2']); c.fill()
        c.move_to(-128,240); c.curve_to(-60,330,40,330,60,300); c.curve_to(20,380,-90,400,-124,350); c.close_path(); col(c,p['d2']); c.fill_preserve(); col(c,INK); c.set_line_width(6); c.stroke()
        c.move_to(128,240); c.curve_to(60,350,-30,350,-60,318); c.curve_to(-20,400,90,410,124,360); c.close_path(); col(c,p['d']); c.fill_preserve(); col(c,INK); c.stroke()
    if k=='contessa':
        for i in range(9): a=math.pi*(.12+.76*i/8); col(c,'#fff7e6'); c.arc(math.cos(a)*56,118+math.sin(a)*46,8,0,7); c.fill_preserve(); col(c,INK); c.set_line_width(2.5); c.stroke()
        # ventaglio
        c.move_to(20,330); 
        for i in range(9): a=-math.pi*.95+i*math.pi*.9/8; c.line_to(20+math.cos(a)*108,330+math.sin(a)*108)
        c.close_path(); col(c,'#e0567a'); c.fill_preserve(); col(c,INK); c.set_line_width(5); c.stroke()
        for i in range(1,8): a=-math.pi*.95+i*math.pi*.9/8; c.move_to(20,330); c.line_to(20+math.cos(a)*104,330+math.sin(a)*104); c.set_line_width(3); c.stroke()
        col(c,p['pelle']); c.arc(20,338,21,0,7); c.fill_preserve(); col(c,INK); c.set_line_width(5); c.stroke()
    # testa
    if k=='contessa': col(c,p['cap']); c.arc(0,-78,44,0,7); c.fill_preserve(); col(c,INK); c.set_line_width(6); c.stroke(); col(c,p['cap']); c.arc(0,-8,90,0,7); c.fill_preserve(); col(c,INK); c.stroke()
    c.save(); c.scale(1,1.12); col(c,p['pelle']); c.arc(0,0,78,0,7); c.fill_preserve(); col(c,INK); c.set_line_width(7); c.stroke(); c.restore()
    if k=='contessa': c.move_to(-82,-12); c.curve_to(-60,-90,60,-90,82,-12); c.curve_to(40,-52,-40,-52,-82,-12); col(c,p['cap']); c.fill()
    if k=='cameriere': c.move_to(-84,-14); c.curve_to(-92,-115,92,-125,84,-14); c.curve_to(60,-50,20,-62,-20,-52); c.curve_to(-50,-46,-70,-36,-84,-14); col(c,p['cap']); c.fill_preserve(); col(c,INK); c.set_line_width(5); c.stroke()
    if k=='collezionista':
        for s in(-1,1): col(c,'#8f8a86'); c.arc(s*77,6,17,0,7); c.fill()
    lamp=(t*.37+p['x']*.01)%1<.03
    gx=6*math.sin(t*.9+p['x']) if k!='cameriere' else 9*(1 if math.sin(t*2.7)>0 else -1)
    for s in(-1,1):
        if lamp: col(c,INK); c.set_line_width(5); c.move_to(s*31-14,-4); c.line_to(s*31+14,-4); c.stroke()
        else: col(c,'#ffffff'); c.save(); c.translate(s*31,-4); c.scale(1,1.15); c.arc(0,0,16,0,7); c.restore(); c.fill_preserve(); col(c,INK); c.set_line_width(4); c.stroke(); c.arc(s*31+gx,-3,7,0,7); c.fill()
        c.set_line_width(7); c.set_line_cap(C.LINE_CAP_ROUND); u=(-8 if k=='cameriere' else 6 if k=='contessa' else 0); c.move_to(s*15,-34+u); c.line_to(s*50,-34-u*.6); col(c,INK if k!='contessa' else '#8d8894'); c.stroke()
    if k=='collezionista': col(c,GOLD); c.set_line_width(5); c.arc(31,-4,25,0,7); c.stroke(); c.move_to(56,0); c.curve_to(70,40,60,80,50,120); c.set_line_width(3); c.stroke()
    col(c,INK); c.set_line_width(5); c.move_to(0,4); c.curve_to(10,22,8,28,-6,28); c.stroke()
    o=abs(math.sin(t*17))*17+4 if parla else 0
    if k=='collezionista': c.move_to(0,36); c.curve_to(-26,28,-50,44,-60,34); c.curve_to(-50,62,-16,58,0,48); c.curve_to(16,58,50,62,60,34); c.curve_to(50,44,26,28,0,36); col(c,'#8f8a86'); c.fill()
    if o: col(c,'#6b1f28'); c.save(); c.translate(0,58); c.scale(1.5,o/14); c.arc(0,0,14,0,7); c.restore(); c.fill()
    else: col(c,INK); c.set_line_width(6); c.move_to(-18,57); c.curve_to(-6,(62 if k!='cameriere' else 52),6,(62 if k!='cameriere' else 64),18,55); c.stroke()
    if k=='cameriere':
        q=(t*.45)%1; col(c,'#9fd8f2'); yy=-40+q*70; c.move_to(66,yy-16); c.curve_to(78,yy,76,yy+10,66,yy+10); c.curve_to(56,yy+10,54,yy,66,yy-16); c.fill()
    c.restore()
def gatto(c,t):
    c.save(); c.translate(178,985); K='#2b2733'
    for s in(-1,1):
        w=math.sin(t*1.7+s)*10; c.move_to(s*20,78); c.curve_to(s*92,88,s*88+w,0,s*62+w,-34); c.curve_to(s*56+w,-58,s*84+w,-66,s*88+w,-44)
        col(c,'#efe6d8'); c.set_line_width(24); c.set_line_cap(C.LINE_CAP_ROUND); c.stroke_preserve(); col(c,K); c.set_line_width(17); c.stroke()
    c.save(); c.scale(1,1.35); c.arc(0,30,46,0,7); c.restore(); col(c,K); c.fill_preserve(); col(c,INK); c.set_line_width(5); c.stroke()
    for s in(-1,1): c.move_to(s*40,-40); c.line_to(s*38,-86); c.line_to(s*8,-62); c.close_path(); col(c,K); c.fill()
    c.arc(0,-28,42,0,7); col(c,K); c.fill()
    for s in(-1,1): col(c,'#f2d64b'); c.save(); c.translate(s*16,-32); c.scale(1,.8 if (t%4)>.12 else .1); c.arc(0,0,10,0,7); c.restore(); c.fill(); col(c,INK); c.rectangle(s*16-2,-39,4,14); c.fill()
    c.restore()
VELO=.3
def stanza(c,t,parla):
    # muro e pavimento
    col(c,WALL); c.rectangle(-2500,-1500,6000,2350); c.fill(); col(c,'#235750')
    for i in range(-14,42):
        c.rectangle(i*86,-1500,30,2350)
    c.fill()
    col(c,'#143733'); c.rectangle(-2500,850,6000,20); c.fill(); col(c,'#5b3524'); c.rectangle(-2500,870,6000,2400); c.fill(); col(c,'#4c2b1d')
    for i in range(12): c.rectangle(-2500,870+i*(26+i*12),6000,5)
    c.fill()
    # vuoto lasciato dal quadro
    col(c,'#2f6a61'); c.rectangle(420,-170,240,180); c.fill(); col(c,INK); c.arc(540,-176,7,0,7); c.fill()
    c.set_dash([14,12]); col(c,'#cfe6dc',.7); c.set_line_width(4); c.rectangle(420,-170,240,180); c.stroke(); c.set_dash([])
    # specchio
    mx,my,mw,mh=95,95,890,600
    col(c,INK); rr(c,mx-34,my-34,mw+68,mh+68,34); c.fill(); col(c,GOLD); rr(c,mx-28,my-28,mw+56,mh+56,30); c.fill(); col(c,'#f3cf7c'); rr(c,mx-14,my-14,mw+28,mh+28,20); c.fill()
    c.save(); rr(c,mx,my,mw,mh,10); c.clip(); col(c,'#7f9d9b'); c.paint(); col(c,'#8fadaa'); c.rectangle(mx,my,mw,330); c.fill()
    # finestra riflessa con pioggia
    col(c,'#2c3a55'); c.rectangle(120,130,150,230); c.fill(); col(c,'#e9ece6'); c.set_line_width(10); c.rectangle(120,130,150,230); c.stroke(); c.move_to(195,130); c.line_to(195,360); c.stroke()
    for p in P:
        c.save(); c.translate(p['x']+157,360+math.sin(t*1.9+p['x'])*2); c.scale(.92,.92); dorso(c,p); c.restore()
    col(c,'#5d7f7c',VELO); c.rectangle(mx,my,mw,mh); c.fill()
    for a,w in((330,60),(420,22)): c.move_to(mx+a,my); c.line_to(mx+a+w,my); c.line_to(mx+a+w-240,my+mh); c.line_to(mx+a-240,my+mh); c.close_path(); col(c,'#ffffff',.13); c.fill()
    c.restore()
    for p in P: davanti(c,p,t,p['k']==parla)
    gatto(c,t)
def draw(c,t,W,H):
    wide=W>H; i=max(k for k,s in enumerate(S) if t>=s[0]); a,b,_=S[i]; e=t-a; end=S[i+1][0] if i<8 else vo.dur; d=end-a
    parla={2:'contessa',4:'collezionista'}.get(i) if t<b else None
    global VELO; VELO=.3 if i<6 else .3*(1-ease(e/.4)) if i==6 else 0
    # camera (centro x,y, zoom): inizio e fine uguali per il ciclo
    BASE=(540,540,1.0); MIR=(697,480,2.35)
    if i==0: cam=(540,540,1+.03*e)
    elif i==1: cam=(540,540,1.1)
    elif i in(2,3,4): x=P[i-2]['x']; cam=[(300,600,1.75+.05*e),(446,600,2.85+.06*e),(966,600,2.62+.05*e)][i-2]
    elif i==5: cam=(540,540,1.0+.02*e)
    elif i==6: q=back(e/.5); cam=tuple(lerp(BASE[j],MIR[j],q) for j in range(3))
    elif i==7: q=ease((e-d+.35)/.35); cam=tuple(lerp((MIR[0],MIR[1],MIR[2]+.08*e)[j],BASE[j],q) for j in range(3))
    else: cam=(540,540,1+.05*math.sin(e/d*math.pi))
    ox,oy=(540,540) if wide else (540,870)
    col(c,WALL); c.paint(); c.save(); c.translate(ox,oy); c.scale(cam[2],cam[2]); c.translate(-cam[0],-cam[1]); stanza(c,t,parla)
    c.restore()
    # luce da giallo
    if i in(6,7):
        q=ease(e/.4) if i==6 else 1-ease((e-d+.35)/.35); x=ox+(697-cam[0])*cam[2]; y=oy+(522-cam[1])*cam[2]; r=lerp(1400,96*cam[2],q)
        c.set_fill_rule(C.FILL_RULE_EVEN_ODD); c.rectangle(0,0,W,H); c.new_sub_path(); c.arc(x,y,r,0,7); col(c,'#0b0a12',.68*q); c.fill(); c.set_fill_rule(C.FILL_RULE_WINDING); c.arc(x,y,r,0,7); col(c,'#ffe08a',q); c.set_line_width(10); c.stroke()
    if wide: g=C.LinearGradient(1000,0,1180,0); g.add_color_stop_rgba(0,.04,.04,.07,0); g.add_color_stop_rgba(1,.04,.04,.07,.88); c.set_source(g); c.rectangle(1000,0,920,1080); c.fill()
    cx=1530 if wide else 540
    if i==0:
        txt(c,'IL QUADRO RUBATO',cx,190 if not wide else 250,82 if not wide else 66,st=INK,sw=22); txt(c,'È IN QUESTA IMMAGINE',cx,280 if not wide else 335,72 if not wide else 58,'#ffe08a',st=INK,sw=20)
    elif i==8: pass
    elif not wide: firma(c,W,60,180)
    else: firma(c,W,1680,40)
    if i==5 and e>d-CONTO-.1:
        r=e-(d-CONTO); n=int(math.ceil(CONTO-r)); f=1-(r%1); yy=250 if not wide else 300
        if 1<=n<=5:
            c.arc(cx,yy,92,0,7); col(c,INK,.85); c.fill(); c.new_sub_path(); c.arc(cx,yy,80,-math.pi/2,-math.pi/2+2*math.pi*f); col(c,'#ffe08a'); c.set_line_width(14); c.stroke(); txt(c,str(n),cx,yy+38,108)
    if i==8 and e>.3: txt(c,'E QUESTA?',cx,240 if not wide else 300,100 if not wide else 84,'#ffe08a',st=INK,sw=24,a=ease((e-.3)/.2))
    captions(c,G,t,cx if wide else 520,1490 if not wide else 600,76,900 if not wide else 700,'#ffe08a',{'specchio','quadro','cameriere','schiena','cinque','facce','secondo','rubato'})
eff=[(0,'thud'),(S[1][0],'whoosh')]+[(S[j][0],'whoosh') for j in(2,3,4)]+[(S[6][0]-CONTO+j,'tick') for j in range(5)]+[(S[6][0],'whoosh'),(S[6][0]+.35,'ding'),(S[8][0],'whoosh'),(S[8][0]+.4,'thud')]
BR=('/home/claude/reel-alloradillo/brani_yt/Evil Bodega.mp3',10)
if __name__=='__main__':
    print(vo.dur,[round(s[0],1) for s in S])
    if sys.argv[1]=='s':
        Q=lambda j,x:S[j][0]+x
        stills(draw,[.5,Q(2,1),Q(3,1),Q(4,1),S[6][0]-2.5,Q(6,.9),Q(8,1.2)],1080,1920,'s1.jpg',.3); stills(draw,[.5,Q(7,1)],1920,1080,'s2.jpg',.4)
    else:
        mix(vo,eff,*BR,'specchio.wav'); render(draw,vo.dur,1080,1920,'specchio_v.mp4','specchio.wav'); render(draw,vo.dur,1920,1080,'specchio_o.mp4','specchio.wav')
