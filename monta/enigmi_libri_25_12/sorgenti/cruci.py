from com2 import *
import json
V=sys.argv[1]; VE='#1d4a36'; AR='#e4633a'; CR='#fbf3e2'
def tess(c,l,x,y,s,k=CR,h=INK,rot=0,p=1,a=1):
    if p<=0: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(p,p)
    rr(c,-s/2+3,-s/2+9,s,s,s*.13); col(c,'#000000',.32*a); c.fill()
    rr(c,-s/2,-s/2,s,s,s*.13); col(c,k,a); c.fill(); rr(c,-s/2,s/2-s*.09,s,s*.09,s*.05); col(c,'#000000',.10*a); c.fill()
    if l: 
        font(c,'Atkinson Hyperlegible',s*.74); e=c.text_extents(l); c.move_to(-e[2]/2-e[0],s*.26); col(c,h,a); c.show_text(l)
    c.restore()
def panno(c,k,k2):
    g=C.RadialGradient(540,800,100,540,900,1300); g.add_color_stop_rgb(0,*rgb(k)); g.add_color_stop_rgb(1,*rgb(k2)); c.set_source(g); c.paint()
def fine(c,t): finale(c,t,'alloradillo.com/giochi','Nel libro: 80 giochi stampati in grande',CC,lambda: panno(c,'#2c6b4f','#123023'))
rng=np.random.default_rng(7)
if V=='c1':
    R=['CHI','DORME','NON','PIGLIA','PESCI']; S=128; pos=[]; n=0
    for i,r in enumerate(R):
        for j,l in enumerate(r):
            if l!=' ': pos.append((l,500+(j-(len(r)-1)/2)*(S+8),540+i*(S+26),n)); n+=1
    fly=[(rng.uniform(-420,420),rng.uniform(-900,-500),rng.uniform(-5,5)) for _ in pos]
    def d(c,t,W,H):
        if t>=15: return fine(c,t-15)
        panno(c,'#f3b63f','#d98a1f'); T0=-.55
        for l,x,y,i in pos:
            v=l in 'AEIOU'
            if v:
                tess(c,None,x,y,S,'#b8741a',p=1 if t>T0 else 0,a=.55)
        for l,x,y,i in pos:
            v=l in 'AEIOU'
            if not v: tess(c,l,x,y,S)
            else:
                q=(t-T0-i*.018)/1.0; dx,vy,ro=fly[i]
                if q<1.6:
                    q=max(0,q); xx=x+dx*q; yy=y+vy*q+2600*q*q*.9; tess(c,l,xx,yy,S,AR,'#ffffff',ro*q)
        if t<2.3: fascia(c,['AIUTO!','LE VOCALI SONO SCAPPATE'],150,112)
        elif t<12.2: fascia(c,['CHE PROVERBIO ERA?','HAI 9 SECONDI'],150,112,back((t-2.3)/.3)); conto(c,t,3,9,500,1390,84)
        else: fascia(c,['L’HAI LETTO LO STESSO?','SCRIVILO QUI SOTTO'],150,112,back((t-12.2)/.3))
    fai('cruci_1_vocali',d,19.4,[(.0,'whoosh'),(2.3,'pop')]+ticks(3,9)+[(12.3,'thud'),(15,'whoosh')],'Little Samba.mp3',30,[0,1.15,1.6,6,13,17])
if V=='c2':
    P='TACCHINO'; S=106; OR=[6,3,0,5]; T=[4.6,7.0,9.4,11.8]
    def d(c,t,W,H):
        if t>=17: return fine(c,t-17)
        panno(c,'#f8efdc','#e9d8b4')
        for y in range(0,1920,64): c.move_to(0,y); c.line_to(W,y)
        c.set_line_width(2); col(c,'#c9b58a',.35); c.stroke()
        if t<12.0+2: fascia(c,['8 LETTERE: FA LA RUOTA','MA NON È IL PAVONE'],150,108,1+.03*math.sin(t*3) if t<3 else 1)
        else: fascia(c,['A QUALE LETTERA','L’HAI INDOVINATO?'],150,108,back((t-14)/.3))
        rr(c,70,560,940,300,20); col(c,'#ffffff'); c.fill_preserve(); c.set_line_width(6); col(c,INK); c.stroke()
        rr(c,70,560,300,76,20); col(c,VE); c.fill(); txt(c,'1 orizzontale',220,612,38,'#ffffff')
        txt(c,'Grosso volatile da cortile',540,725,56,INK,f='Atkinson Hyperlegible'); txt(c,'che fa la ruota',540,800,56,INK,f='Atkinson Hyperlegible')
        for i,l in enumerate(P):
            x=492+(i-3.5)*(S+6); y=1040; rr(c,x-S/2,y-S/2,S,S,8); col(c,'#ffffff'); c.fill_preserve(); c.set_line_width(6); col(c,INK); c.stroke()
            if i in OR and t>=T[OR.index(i)]:
                t0=T[OR.index(i)]; q=(t-t0)/.35; tess(c,l,x,y-260*(1-out(q)),S-14,AR,'#ffffff',(1-out(q))*.8)
        n=sum(t>=k for k in T); 
        scritta(c,'Nessun aiuto…' if n==0 else ('1 lettera' if n==1 else f'{n} lettere'),1220,66,VE,st=None)
        for i in range(4): c.new_sub_path(); c.arc(540+(i-1.5)*70,1300,22,0,7); col(c,AR if i<n else '#cbb98f'); c.fill()
    fai('cruci_2_ruota',d,21.4,[(k+.3,'pop') for k in T]+[(1.6+i,'tick') for i in range(3)]+[(14,'thud'),(17,'whoosh')],'Mas Cafe.mp3',20,[0,5.2,9.9,12.5,15,19])
if V=='c3':
    D=json.load(open(R+'libri/cruciverba/giochi/vol1/cerca/cp22.json')); G=D['griglia']; w=77; X0=492-5.5*w; Y0=560
    rr_=dict((p['parola'],p) for p in D['parole']); vp=rr_['VIPERA']
    cells=[(vp['riga']+i,vp['col']) for i in range(6)]
    assert ''.join(G[r][k] for r,k in cells)=='VIPERA'
    def d(c,t,W,H):
        if t>=20: return fine(c,t-20)
        panno(c,'#3f7f52','#17402a')
        rr(c,X0-w*.75,Y0-w*.75,w*12.5,w*12.5,18); col(c,'#0f2a1c',.6); c.fill()
        T1=13.2
        for r in range(12):
            for k in range(12):
                hi=(r,k) in cells and t>T1+cells.index((r,k))*.16; q=1
                if hi: q=1+.25*math.sin(min(1,(t-T1-cells.index((r,k))*.16)/.35)*math.pi)
                tess(c,G[r][k],X0+k*w,Y0+r*w,w-8,'#ffd21f' if hi else CR,INK,0,q)
        if t<12.8:
            fascia(c,['C’È UNA VIPERA NELL’ERBA','TROVALA IN 10 SECONDI'],140,108); pass
            conto(c,t,2.6,10,860,470,60) if False else conto(c,t,2.6,10,492,Y0+w*12.55,62)
        elif t<15.2: fascia(c,['ECCOLA!'],190,130,back((t-12.8)/.3))
        else: fascia(c,['CI SONO ALTRI ANIMALI','QUALE VEDI PER PRIMO?'],140,108,back((t-15.2)/.3))
    fai('cruci_3_vipera',d,24.4,ticks(2.6,10)+[(13.2+.16*i,'pop') for i in range(6)]+[(15.2,'thud'),(20,'whoosh')],'Running Errands.mp3',30,[0,5,13.6,14.8,17,23])
if V=='c4':
    Q=[('IRVED','VERDI','La Traviata è sua','FACILE'),('UCPICIN','PUCCINI','La Bohème è sua','MEDIO'),('TOOLEL','OTELLO','Il geloso di Desdemona','DIFFICILE')]
    Ts=[1.8,6.6,11.4]
    def d(c,t,W,H):
        if t>=18.6: return fine(c,t-18.6)
        panno(c,'#a3202c','#4d0c14')
        for i in range(-1,12):
            g=C.LinearGradient(i*100,0,i*100+100,0); g.add_color_stop_rgba(0,0,0,0,.28); g.add_color_stop_rgba(.5,1,1,1,.05); g.add_color_stop_rgba(1,0,0,0,.28); c.set_source(g); c.rectangle(i*100,0,100,1920); c.fill()
        if t<16.2: fascia(c,['LETTERE IN DISORDINE','IL TERZO LO SBAGLIANO IN TANTI'] if False else ['TRE NOMI DELL’OPERA','RIMETTI A POSTO LE LETTERE'],140,108)
        else: fascia(c,['QUANTI NE HAI PRESI?','DA 0 A 3'],140,112,back((t-16.2)/.3))
        for j,(m,s,ind,lv) in enumerate(Q):
            assert sorted(m)==sorted(s); t0=Ts[j]; y=610+j*330; n=len(m); S=116
            if j and t<t0: 
                scritta(c,'?',y+45,120,'#ffffff',st=None) ; continue
            rr(c,540-150,y-150,300,58,12); col(c,GI); c.fill(); txt(c,lv,540,y-106,42,INK,f='Anton',b=False)
            for i,l in enumerate(m):
                q=out((t-t0+(3 if j==0 else 0)-i*.05)/.4); wob=.06*math.sin(t*2.2+i*1.7+j)
                tess(c,l,540+(i-(n-1)/2)*(S+10),y-20+10*math.sin(t*1.9+i*2.1),S,rot=wob,p=q)
            txt(c,ind,540,y+116,54,'#ffffff')
            conto(c,t,t0,4,770,y-124,50)
    fai('cruci_4_opera',d,23,[(t0+i,'tick') for t0 in Ts for i in range(4)]+[(6.6,'pop'),(11.4,'pop'),(16.2,'thud'),(18.6,'whoosh')],'Last Cappuccino in Rio.mp3',60,[0,4,8,13,17,20.5])
if V=='c5':
    W_=['LUNA','LANA','SANA','SALA','SOLA','SOLE']; I=[None,'La danno le pecore','In buona salute','Stanza grande','Senza compagnia',None]
    for a,b in zip(W_,W_[1:]): assert sum(x!=y for x,y in zip(a,b))==1
    S=122; ys=[500+i*172 for i in range(6)]
    def mix2(a,b,q): return tuple(lerp(x,y,q) for x,y in zip(rgb(a),rgb(b)))
    def d(c,t,W,H):
        if t>=19: return fine(c,t-19)
        g=C.LinearGradient(0,0,0,1920); g.add_color_stop_rgb(0,*rgb('#0f1842')); g.add_color_stop_rgb(.38,*rgb('#4b3a86')); g.add_color_stop_rgb(.68,*rgb('#f08a4b')); g.add_color_stop_rgb(1,*rgb('#ffd87a')); c.set_source(g); c.paint()
        for i in range(40): c.arc((i*271)%1080,(i*137)%760,2+i%3,0,7); col(c,'#ffffff',.35+.3*math.sin(t*2+i)); c.fill()
        c.arc(905,500,62,0,7); col(c,'#fff6d8'); c.fill(); c.arc(932,482,56,0,7); col(c,'#212252'); c.fill()
        c.save(); c.translate(905,ys[5]); c.rotate(t*.3)
        for k in range(12): c.rotate(math.pi/6); c.rectangle(-7,70,14,30); col(c,'#fff2a8'); c.fill()
        c.arc(0,0,58,0,7); c.fill(); c.restore()
        if t<16.4: fascia(c,['DALLA LUNA AL SOLE','CAMBIA UNA LETTERA PER VOLTA'],120,104)
        else: fascia(c,['CI SEI ARRIVATO?','SCRIVI LE 3 PAROLE'],120,108,back((t-16.4)/.3))
        A=[None,2.4,4.6,7.6,10.6,None]
        for i,w in enumerate(W_):
            for j in range(4):
                x=300+(j-1.5)*(S+8); y=ys[i]
                if i in(0,5): tess(c,w[j],x,y,S,GI)
                elif i==1 and t>=3.6: 
                    ch=j==1; q=(t-3.6)/.35; tess(c,w[j],x,y,S,AR if ch else CR,'#ffffff' if ch else INK,p=back(q) if ch else 1)
                elif i==1 and t>=2.4: tess(c,'LUNA'[j] if j!=1 else '?',x,y,S,CR)
                else:
                    on=A[i] and t>=A[i]; rr(c,x-S/2,y-S/2,S,S,14); col(c,'#ffffff',.9 if on else .3); c.fill()
                    if on: txt(c,'?',x,y+34,84,'#a08fc0',f='Atkinson Hyperlegible')
            if I[i] and t>=A[i]:
                q=back((t-A[i])/.35); c.save(); c.translate(585,ys[i]); c.scale(q,q); font(c,'Inter ExtraBold',40); L=wrap(c,I[i],48,350)
                for n,l in enumerate(L): txt(c,l,0,(n-(len(L)-1)/2)*56+17,48,'#ffffff',al='l',st=INK,sw=10)
                c.restore()
        conto(c,t,12.2,4,540,1500,62)
    fai('cruci_5_luna',d,23.4,[(2.4,'pop'),(3.6,'ding'),(4.6,'pop'),(7.6,'pop'),(10.6,'pop')]+ticks(12.2,4)+[(16.4,'thud'),(19,'whoosh')],'Candy Apple Town.mp3',30,[0,3,5,11.5,17,21])
