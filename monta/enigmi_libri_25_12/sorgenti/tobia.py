from com2 import *
V=sys.argv[1]
def M(p,crop): # mappa px originali -> px a schermo
    k=1080/(crop[2]-crop[0]); return lambda x,y,oy: ((x-crop[0])*k,oy+(y-crop[1])*k)
if V=='t1':
    cr=(765,0,2155,1792); A=img(COP+'V03_prima.png',cr); B=img(COP+'V03_dopo.png',cr); bg=fondo(COP+'V03_prima.png'); Y=330; m=M(0,cr)
    def d(c,t,W,H):
        if t>=18.6: return fine_tobia(c,t-18.6,bg)
        put(c,bg,0,0); z=1+.03*ease(t/5)
        c.save(); s=A if t<5.6 else B; put(c,s,0,Y); c.restore()
        if t<5.2: fascia(c,['MEMORIZZA QUESTA VETRINA','HAI 5 SECONDI'],80,96); conto(c,t,.2,5,150,1500)
        elif t<6.0:
            q=ease((t-5.2)/.35) if t<5.6 else 1-ease((t-5.65)/.35)
            col(c,INK); c.rectangle(0,0,W,H/2*q); c.fill(); c.rectangle(0,H-H/2*q,W,H/2*q); c.fill()
        elif t<13: fascia(c,['VENTI MINUTI DOPO','4 COSE SONO CAMBIATE'],80,96); conto(c,t,6.5,6,150,1500)
        else:
            fascia(c,['ECCONE TRE'] if t<16 else ['E LA QUARTA?','SCRIVILA NEI COMMENTI'],80,96,back((t-(13 if t<16 else 16))/.3))
            cerchio(c,*m(1195,660,Y),120,t,13.2); cerchio(c,*m(1375,900,Y),135,t,14.0); cerchio(c,*m(1283,1290,Y),100,t,14.8)
    fai('tobia_1_vetrina',d,23.2,ticks(.2,5)+[(5.25,'whoosh')]+ticks(6.5,6)+[(13.2,'pop'),(14.,'pop'),(14.8,'pop'),(16,'thud'),(18.6,'whoosh')],'Evil Bodega.mp3',20,[0,3,5.4,8,15.5,17,20.5])
if V=='t2':
    cr=(470,590,2010,1690); A=img(COP+'F03_prima.png',cr,1000); B=img('F03_dopo_traversa.png',cr,1000); bg=fondo(COP+'F03_prima.png',.5); h=A.get_height(); Y1,Y2=300,300+h+26
    k=1000/1540
    def pt(x,y,oy): return 40+(x-470)*k, oy+(y-590)*k
    def d(c,t,W,H):
        if t>=17.4: return fine_tobia(c,t-17.4,bg)
        put(c,bg,0,0)
        for s,y,l in ((A,Y1,'PRIMA'),(B,Y2,'DOPO')):
            put(c,s,40,y); rr(c,40,y,1000,h,4); c.set_line_width(8); col(c,'#ffffff'); c.stroke()
            rr(c,56,y+16,190,62,8); col(c,INK); c.fill(); txt(c,l,151,y+65,44,GI,f='Anton',b=False)
        if t<3: fascia(c,['IL LADRO È PASSATO DI QUI','TROVA 4 DIFFERENZE'],36,92)
        elif t<13.2: fascia(c,['TROVA 4 DIFFERENZE','IL LADRO È PASSATO DI QUI'],36,92); conto(c,t,3,10,540,Y2-10,68)
        else:
            fascia(c,['IL GATTO È INNOCENTE','DORME DOVE VUOLE'] if t<15.3 else ['MA IL LADRO SI È TRADITO','DOVE? SCRIVILO'],36,92,back((t-(13.2 if t<15.3 else 15.3))/.3))
            cerchio(c,*pt(1690,1040,Y1),150,t,13.4,'#2f7bd8'); cerchio(c,*pt(1700,1510,Y2),130,t,13.7,'#2f7bd8')
    fai('tobia_2_gatto',d,22,ticks(3,10)+[(13.4,'pop'),(13.7,'pop'),(15.3,'thud'),(17.4,'whoosh')],'Jane Street.mp3',60,[0,5,14.5,16.5,19.5])
if V=='t3':
    cr=(270,100,2390,1792); A=img(COP+'V07_prima.png',cr,1500); B=img(COP+'V07_dopo.png',cr,1500); bg=fondo(COP+'V07_prima.png',.55); hh=A.get_height()
    P=1.5; T0=2.4; N=8
    def d(c,t,W,H):
        fine=T0+P*N+2.6
        if t>=fine: return fine_tobia(c,t-fine,bg)
        put(c,bg,0,0); b=False
        if t>=T0: b=int((t-T0)/P)%2==0
        if t>T0+P*N: b=True
        z=1080/1500; Y=400; c.save(); c.translate(0,Y); c.scale(z,z); put(c,A,0,0)
        q=1.0 if b else 0.
        if q: put(c,B,0,0)
        c.restore(); hs=hh*z
        c.rectangle(0,Y-5,W,10); c.rectangle(0,Y+hs-5,W,10); col(c,'#ffffff'); c.fill()
        rr(c,390,Y+hs+36,300,96,12); col(c,GI if b else '#ffffff'); c.fill(); txt(c,'10:30' if b else '10:00',540,Y+hs+110,72,INK,f='Anton',b=False)
        if t<T0+P*N: fascia(c,['STESSA FOTO, MEZZ’ORA DOPO','QUANTE COSE CAMBIANO?'],90,100)
        else: fascia(c,['TOBIA NE HA VISTE 4','QUAL È LA PIÙ DIFFICILE?'],90,104,back((t-T0-P*N)/.3))
    fai('tobia_3_ponte',d,T0+P*N+2.6+4.4,[(T0+P*i,'pop') for i in range(N)]+[(T0+P*N,'thud'),(T0+P*N+2.6,'whoosh')],'Bossa Sonsa.mp3',30,[0,2.8,4.4,15,19])
if V=='t4':
    cr=(330,0,1990,1792); A=img(COP+'R05_prima.png',cr,890); B=img(COP+'R05_dopo.png',cr,890); bg=fondo(COP+'R05_prima.png',.42)
    k=890/1660; h=A.get_height(); cut=930; Y=290
    def pt(x,y): return 50+(x-330)*k, Y+y*k
    S=[('VIRGINIA','arriva in cima','suole nere'),('NAZARENO','non ci arriva','suole pulite'),('LEANDRO','non ci arriva','suole nere')]
    def d(c,t,W,H):
        if t>=22: return fine_tobia(c,t-22,bg)
        put(c,bg,0,0); c.save(); c.rectangle(50,Y,890,cut); c.clip(); put(c,A if t<2.8 else B,50,Y); c.restore(); c.rectangle(50,Y,890,cut); c.set_line_width(8); col(c,'#ffffff'); c.stroke()
        if t<2.8:
            fascia(c,['GUARDA LA CORNICE','STANNO PER RUBARLA'],40,94)
            cerchio(c,*pt(540,265),130,t,-1)
        elif t<6: fascia(c,['SPARITA!','QUALCUNO HA USATO LO SGABELLO'],40,94,back((t-2.8)/.3))
        elif t<9: fascia(c,['E HA PESTATO I CARBONCINI','ORA HA LE SUOLE NERE'],40,94,back((t-6)/.3))
        elif t<19: fascia(c,['TRE SOSPETTATI','CHI HA PRESO LA CORNICE?'],40,94,back((t-9)/.3))
        else: fascia(c,['NOI LO SAPPIAMO','TU SCRIVI IL NOME'],40,94,back((t-19)/.3))
        if t>=2.8: cerchio(c,*pt(605,1150),105,t,3.4)
        if t>=6: cerchio(c,*pt(640,1510),130,t,6.3)
        for i,(n,a,b) in enumerate(S):
            q=back((t-9.2-i*.35)/.35) if t>9.2+i*.35 else 0
            if q:
                x=50+i*302; c.save(); c.translate(x+143,1350); c.scale(q,q); rr(c,-143,-110,286,232,18); col(c,'#fffaf0'); c.fill_preserve(); c.set_line_width(7); col(c,INK); c.stroke()
                rr(c,-143,-110,286,74,18); col(c,GI); c.fill(); txt(c,n,0,-54,50,INK,f='Anton',b=False)
                txt(c,a,0,18,38,INK); txt(c,b,0,82,42,INK); c.restore()
        conto(c,t,11,8,830,400,80)
    fai('tobia_4_cornice',d,26.4,[(2.8,'whoosh'),(3.4,'pop'),(6.3,'pop'),(9.2,'pop'),(9.55,'pop'),(9.9,'pop')]+ticks(11,8)+[(22,'whoosh')],'Twin Lynches.mp3',30,[0,4.4,7.5,13,20,24])
if V=='t5':
    cr=(400,250,2320,1700); A=img(COP+'F12_prima.png',cr); B=img(COP+'F12_dopo.png',cr); bg=fondo(COP+'F12_prima.png',.5); Y=430; m=M(0,cr)
    L=[('A',700,1130,'la tovaglia tirata'),('B',960,1500,'il carboncino a terra'),('C',1950,1330,'la macchia di sole')]
    def d(c,t,W,H):
        if t>=17.2: return fine_tobia(c,t-17.2,bg)
        put(c,bg,0,0); put(c,A if t<3 else B,0,Y); hs=A.get_height(); c.rectangle(0,Y-4,W,8); c.rectangle(0,Y+hs-4,W,8); col(c,'#ffffff'); c.fill()
        if t<3: fascia(c,['TRA POCO SPARISCE LA BROCCA','TROVA L’INDIZIO CHE NON C’ENTRA'],150,110); cerchio(c,*m(1235,515,Y),125,t,-1)
        elif t<6.6: fascia(c,['L’HANNO RUBATA','E ALTRE 3 COSE SONO CAMBIATE'],150,110,back((t-3)/.3))
        elif t<14.6: fascia(c,['UNA NON C’ENTRA COL LADRO','QUALE?'],150,110,back((t-6.6)/.3))
        else: fascia(c,['A, B O C?','SCRIVILO QUI SOTTO'],150,110,back((t-14.6)/.3))
        for i,(l,x,y,tx) in enumerate(L):
            t0=3.6+i*.8
            if t>t0:
                q=back((t-t0)/.35); X,Yy=m(x,y,Y); c.save(); c.translate(X,Yy); c.scale(q,q); c.arc(0,0,56,0,7); col(c,GI); c.fill_preserve(); c.set_line_width(8); col(c,INK); c.stroke(); txt(c,l,0,30,76,INK,f='Anton',b=False); c.restore()
                scritta(c,f'{l}  {tx}',1335+i*76,54,'#ffffff',maxw=760,x=430)
        conto(c,t,7,7,860,1400,92)
    fai('tobia_5_brocca',d,21.8,[(3,'whoosh')]+[(3.6+.8*i,'pop') for i in range(3)]+ticks(7,7)+[(14.6,'thud'),(17.2,'whoosh')],'Last Cappuccino in Rio.mp3',25,[0,3.3,6.2,10,15.5,19])
