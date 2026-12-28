"""Il palazzo che girò con 600 persone dentro (Indiana Bell, Indianapolis 1930). Uso: python3 palazzo.py s|r"""
import sys,os
_H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_H); sys.path.insert(0,os.path.join(_H,'..','..','..','posti_impossibili'))
from serie import *
import serie
from allinea import Parlato
from gigante import gigante,titolo2,f_,terra,pala,baffi,bombetta,cappello,cuffia,gente
Yl='#ffe08a'
vo=Parlato(_H+'/voce_palazzo',[
 ('a',["Questo palazzo pesa|undicimila tonnellate.","E sta girando|su sé stesso…","con 600 persone|dentro.","Che lavorano!"]),
 ('a',["Indianapolis,|1930.","La società dei telefoni|vuole una sede|più grande,","proprio lì.","Ma i telefoni|non si possono|spegnere."]),
 ('a',["Allora sollevano|il palazzo,","lo mettono|sui rulli…","e lo girano|di 90 gradi.","40 centimetri|all'ora."]),
 ('b',["Luce, acqua|e telefoni","restano attaccati:","fili e tubi,|li hanno allungati|apposta.","E la passerella|d'ingresso","si muove insieme|al palazzo."]),
 ('b',["Dopo un mese|è arrivato.","E qualcuno, dentro,","giurò di non essersi|accorto di niente."]),
 ('b',["Domani:","un gigante|di pietra…","e il falso|di un falso."])],v=1.23,gap=.18,coda=.8)
I,T=vo.I,vo.T; FIN=vo.dur
E_=.36  # inclinazione della camera
def proj(x,y,z,th,cx,cy,s): X=x*math.cos(th)-y*math.sin(th); Y=x*math.sin(th)+y*math.cos(th); return cx+X*s,cy+Y*s*E_-z*s*.95
def palazzo(c,cx,cy,s,th,t,gente_=1,A=200,B=140,H=560,piani=7,k=('#d98f5c','#b86f42','#efc59a'),luci=1):
    """scatola in proiezione vera: th = angolo; (cx,cy) = centro della base a terra"""
    P=lambda x,y,z:proj(x,y,z,th,cx,cy,s)
    lati=[((-A,B),(A,B),0,5),((A,B),(A,-B),1,3),((A,-B),(-A,-B),0,5),((-A,-B),(-A,B),1,3)]
    vis=[]
    for a,b,q,n in lati:
        nx,ny=(b[1]-a[1]),-(b[0]-a[0]); ny2=nx*math.sin(th)+ny*math.cos(th)
        if ny2<0: nx,ny=-nx,-ny
        mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2; fy=mx*math.sin(th)+my*math.cos(th); vis.append((fy,a,b,q,n))
    for fy,a,b,q,n in sorted(vis):
        if fy<=0.5: continue
        x0,x1=P(*a,0)[0],P(*b,0)[0]
        if x0>x1: a,b=b,a
        pt=lambda u,z:P(lerp(a[0],b[0],u),lerp(a[1],b[1],u),z)
        def quad(u0,u1,z0,z1): c.move_to(*pt(u0,z0)); c.line_to(*pt(u1,z0)); c.line_to(*pt(u1,z1)); c.line_to(*pt(u0,z1)); c.close_path()
        lu=abs(pt(1,0)[0]-pt(0,0)[0]); chiaro=fy*1.0/max(A,B); quad(0,1,0,H); f_(c,mixc(k[1],k[0],cl(.25+chiaro)),9)
        quad(0,1,0,34); f_(c,mixc('#8b7f78','#b5a89f',chiaro),6); quad(-.015,1.015,H-26,H+14); f_(c,k[2],7)
        if lu<26*s: continue
        for r in range(piani):
            z0=62+r*70; 
            for w in range(n):
                u0=(w+.20)/n; u1=(w+.80)/n
                if r==0 and w==n//2 and q==0: quad(u0,u1,34,128); f_(c,'#5a3420',6); continue
                quad(u0,u1,z0,z0+46); on=((r*5+w*3+q)%7)!=0; f_(c,'#ffe9a0' if on and luci else '#5d7fa8',5)
                if gente_ and on and lu>90*s:
                    mx,my=pt((u0+u1)/2,z0+20); ww=lu*(u1-u0); sq=min(1,ww/(34*s)); hy=2.5*s*math.sin(t*5+r*1.7+w)
                    c.save(); quad(u0,u1,z0+2,z0+44); c.clip(); c.translate(mx,my+hy); c.scale(s*sq,s); col(c,('#c8454f','#3f7fb8','#3f9c8f','#7a5bb0')[(r+w)%4]); c.rectangle(-11,6,22,24); c.fill(); c.arc(0,-3,9.5,0,7); col(c,SK if (r+w)%3 else '#a8704a'); c.fill(); c.arc(0,-6,11,math.pi,0); st(c,4,('#3a2320','#8a4a2a','#2b2430')[(r*2+w)%3]); c.restore()
    c.new_path(); [ (c.move_to if n==0 else c.line_to)(*P(x,y,H+14)) for n,(x,y) in enumerate(((-A-4,-B-4),(A+4,-B-4),(A+4,B+4),(-A-4,B+4)))]; c.close_path(); f_(c,k[2],8)
    c.new_path(); [ (c.move_to if n==0 else c.line_to)(*P(x,y,H+14)) for n,(x,y) in enumerate(((-A+18,-B+18),(A-18,-B+18),(A-18,B-18),(-A+18,B-18)))]; c.close_path(); f_(c,'#a8785a',5)
    x,y=P(0,0,H+14); c.move_to(x,y); c.line_to(x,y-90*s); st(c,9); bandiera_us(c,x,y-90*s,s,t)
def bandiera_us(c,x,y,s,t): w=9*math.sin(t*6); c.move_to(x,y); c.line_to(x+74*s,y+16*s+w*s); c.line_to(x,y+36*s); c.close_path(); f_(c,'#e2464f',6)
def piattaforma(c,cx,cy,s,th,t,R=(238,178),rulli=1,z=0):
    P=lambda x,y,zz:proj(x,y,zz,th,cx,cy,s); A,B=R
    if rulli:
        for n in range(9):
            u=lerp(-A+14,A-14,n/8); c.move_to(*P(u,-B-14,-4)); c.line_to(*P(u,B+14,-4)); st(c,24*s); c.move_to(*P(u,-B-14,-4)); c.line_to(*P(u,B+14,-4)); st(c,13*s,'#c9ccd3')
    for zz,k in((4,'#8a5a33'),(22,'#c08a55')): 
        c.new_path(); [ (c.move_to if n==0 else c.line_to)(*P(x,y,zz)) for n,(x,y) in enumerate(((-A,-B),(A,-B),(A,B),(-A,B)))]; c.close_path(); f_(c,k,8)
def citta(c,t,ks=('#7cc4ea','#c4e7f5','#fdf4dd'),y=1010,k='#c9b48e',dx=0,nu=1):
    grad(c,0,y,ks); [nuvola(c,a+t*10,b,s) for a,b,s in((150,560,.6),(930,500,.7)) if nu]
    for n in range(-2,14):
        x=n*120-((dx)%120)*1; j=n+int(dx//120); h=130+((j*79)%170); c.rectangle(x,y-h,112,h+20); f_(c,('#9fb6cf','#b5a7c4','#a9c4bd','#c9b3a3')[j%4],7)
        for r in range(int(h//52)):
            for w in range(2): c.rectangle(x+22+w*42,y-h+22+r*48,24,26); col(c,'#eaf3fb',.8); c.fill()
    grad(c,y,1960,(k,'#9a835f')); c.move_to(-10,y); c.line_to(1100,y); st(c,9)
def freccia(c,cx,cy,rx,ry,a0,a1,p,k=Yl):
    a=lerp(a0,a1,p); n=26
    for w,h in((36,INK),(20,k)):
        for j in range(n+1): q=lerp(a0,a,j/n); (c.move_to if j==0 else c.line_to)(cx+rx*math.cos(q),cy+ry*math.sin(q))
        st(c,w,h)
    d=1 if a1>a0 else -1; x,y=cx+rx*math.cos(a),cy+ry*math.sin(a); r=math.atan2(ry*math.cos(a)*d,-rx*math.sin(a)*d); c.save(); c.translate(x,y); c.rotate(r); c.move_to(-12,-40); c.line_to(52,0); c.line_to(-12,40); c.close_path(); f_(c,k,9); c.restore()
def operaio(c,x,p,s,t,spec=1,q=0,br=None): 
    a=abs(math.sin(t*4+q)); persona(c,x,p,s,t+q,'#d9843b',br or (.2,.35+.45*a),spec=spec,cap=False,occhi='n',gx=.8); sulla_testa(c,x,p,s,lambda c:(baffi(c,'#4a3328',.9),c.move_to(-112,-58),c.curve_to(-112,-180,112,-180,112,-58),c.close_path(),f_(c,'#6b7a94'),c.move_to(40,-70),c.curve_to(100,-92,170,-80,178,-56),c.line_to(40,-52),c.close_path(),f_(c,'#55627a')),spec,t+q)
def martinetto(c,x,y,s,t,q=0,spec=1):
    a=.5*math.sin(t*4+q); c.save(); c.translate(x,y); c.scale(s*spec,s); rr(c,-46,-90,92,90,10); f_(c,'#c8323a',8); c.rectangle(-18,-130,36,44); f_(c,'#c9ccd3',7); c.translate(30,-66); c.rotate(.9+a*.5); c.move_to(0,0); c.line_to(0,-170); st(c,20); c.move_to(0,0); c.line_to(0,-170); st(c,9,'#e9e2d2'); c.restore()
def lumaca(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s); w=5*math.sin(t*5); c.move_to(-120,0); c.curve_to(-60,-40,40,-40,70-w,-30); c.curve_to(80,-90,96,-120,120,-120); c.curve_to(160,-120,160,-60,140,-20); c.curve_to(136,0,120,0,100,0); c.close_path(); f_(c,'#f0c98f',9)
    for q in(104,140): c.move_to(q,-116); c.line_to(q+8,-168); st(c,9); c.arc(q+9,-174,13,0,7); f_(c,'#ffffff',6); c.arc(q+13,-174,5,0,7); col(c,INK); c.fill()
    c.arc(134,-66,16,.2,math.pi*.8); st(c,6); c.arc(-10,-82,74,0,7); f_(c,'#d9643b',10); c.arc(-10,-82,46,0,5.2); st(c,9,'#8a3518'); c.arc(-14,-80,20,0,4.6); st(c,8,'#8a3518'); c.restore()
def tubo(c,P,k,w=26):
    for l,h in((w+16,INK),(w,k)): c.move_to(*P[0]); c.curve_to(*P[1],*P[2],*P[3]); st(c,l,h)
    c.move_to(*P[0]); c.curve_to(*P[1],*P[2],*P[3]); c.set_dash([4,34]); st(c,w*.5,'#ffffff'); c.set_dash([])
def telefonista(c,x,p,s,t,b,occ='n',gx=0,gy=0,br=(.1,.9)):
    persona(c,x,p,s,t,'#3f9c8f',br,cap=False,bocca=b,occhi=occ,gx=gx,gy=gy)
    def capo(c):
        c.move_to(-120,30); c.curve_to(-150,-180,150,-180,120,30); c.curve_to(110,-60,60,-104,0,-98); c.curve_to(-60,-104,-110,-60,-120,30); c.close_path(); f_(c,'#8a3f2a'); c.arc(0,-6,132,math.pi*1.08,math.pi*1.92); st(c,20); c.arc(0,-6,132,math.pi*1.08,math.pi*1.92); st(c,9,'#c9ccd3')
        for q in(-1,1): rr(c,q*122-20,-34,40,74,16); f_(c,'#2b2738',7)
        c.move_to(120,30); c.curve_to(110,90,80,100,44,92); st(c,9); c.arc(40,90,13,0,7); f_(c,'#2b2738',5)
    sulla_testa(c,x,p,s,capo,1,t)
TA=[0,I(1),T(1,3),I(2),T(2,3),I(3),T(3,3),I(4),T(4,1),I(5)]
def draw(c,t):
    i=max(j for j in range(10) if t>=TA[j]-(.04 if j else 1)); e=t-TA[i]; d=(TA[i+1] if i<9 else FIN)-TA[i]; c.save(); entra(c,e+(0 if i else .3))
    if i==0:
        citta(c,t); th=.5+t*.215; col(c,INK,.25); c.save(); c.translate(530,1290); c.scale(1,.36); c.arc(0,0,390,0,7); c.restore(); c.fill()
        piattaforma(c,530,1285,1.25,th,t); palazzo(c,530,1262,1.22,th,t)
        q=(t*.9+.45)%1; freccia(c,530,1300,470,118,2.5,.75,ease(cl(q*1.35)))
        if t>T(0,3)-.05: p=back((t-T(0,3))/.2); c.save(); c.translate(800,640); c.scale(p,p); rr(c,-150,-74,300,130,40); f_(c,'#ffffff',9); c.move_to(-110,50); c.line_to(-150,110); c.line_to(-50,54); c.close_path(); col(c,'#ffffff'); c.fill(); txt(c,'Pronto?',0,16,68,INK); c.restore()
    if i==1:
        citta(c,t,nu=0); g=T(1,1); p=ease((t-g)/.6); col(c,INK,.2); c.save(); c.translate(400,1290); c.scale(1,.3); c.arc(0,0,330,0,7); c.restore(); c.fill()
        if p>.12:
            c.save(); c.rectangle(60,1290-820*p,680,820*p); col(c,'#ffffff',.30); c.fill_preserve(); c.set_dash([30,22]); st(c,14); c.set_dash([30,22]); c.rectangle(60,1290-820*p,680,820*p); st(c,7,Yl); c.set_dash([]); c.restore()
        palazzo(c,400,1270,.98,.42,t)
        if p>.6: txt(c,'SEDE NUOVA',400,570,72,Yl,st=INK,sw=20)
        persona(c,880,1420,.82,t,'#2f3350',(.95 if t>g else .2,.1),cap=False,occhi='n',gx=-1,gy=-.4,bocca=.45*abs(math.sin(t*9)) if t<T(1,3) else 0); c.save(); c.translate(880,1420-640*.82); c.scale(.82,.82); c.move_to(-36,14); c.line_to(0,130); c.line_to(36,14); c.close_path(); f_(c,'#ffffff',7); c.move_to(-12,30); c.line_to(12,30); c.line_to(18,110); c.line_to(0,134); c.line_to(-18,110); c.close_path(); f_(c,'#e2464f',6); c.restore(); sulla_testa(c,880,1420,.82,lambda c:(baffi(c,'#8b8790'),bombetta(c,'#3a3f5b')),1,t)
    if i==2:   # centralino
        grad(c,0,1960,('#3a2a4a','#5a3f63','#7a5570')); rr(c,70,470,940,560,20); f_(c,'#7a4a2b',13); rr(c,104,504,872,430,12); f_(c,'#4a2c1c',8)
        for r in range(4):
            for w in range(8):
                x,y=160+w*108,556+r*100; on=math.sin(t*9+r*2.3+w*1.9)>.2; c.arc(x,y,26,0,7); f_(c,'#ffd23c' if on else '#8a6a4a',7)
                if on: c.arc(x,y,40,0,7); col(c,'#ffd23c',.25); c.fill()
        for n,(a,b,k) in enumerate(((160,484,'#e2464f'),(376,808,'#3f9c8f'),(592,268,'#5b7fe0'),(916,700,'#f2b93b'))): x,y=a,556+(n%4)*100; x2,y2=b,556+((n+2)%4)*100; tubo(c,((x,y),(x,y+230),(x2,y2+230),(x2,y2)),k,12)
        rr(c,40,1000,1000,60,14); f_(c,'#9a623a',11); telefonista(c,540,1660,1.05,t,.55*abs(math.sin(t*12)),occ='g',gx=math.sin(t*5),br=(.95,.95))
        c.rectangle(-20,1330,1120,640); f_(c,'#7a4a2b',12); c.rectangle(-20,1330,1120,44); f_(c,'#9a623a',10)
        for q in(-1,1):
            c.save(); c.translate(540+q*370,1262+8*math.sin(t*30)); c.rotate(.12*math.sin(t*34)); rr(c,-80,-20,160,90,30); f_(c,'#2b2738',9); rr(c,-100,-70,200,44,20); f_(c,'#2b2738',9); c.arc(0,24,26,0,7); f_(c,'#fff6df',6); c.restore()
            for z in(1,2): c.arc(540+q*370,1222,100+z*34,-2.1,-1.04); st(c,10,Yl)
    if i in(3,4):
        citta(c,t); u=ease((t-T(2,0)-.35)/.5); r=ease((t-T(2,1))/.5); th=.42+(math.pi/2)*ease((t-T(2,2))/1.7)+(.05*e if i==4 else 0); y=1240 if i==3 else 1180; s=.98 if i==3 else .86
        col(c,INK,.25); c.save(); c.translate(530,y+20); c.scale(1,.33); c.arc(0,0,330,0,7); c.restore(); c.fill()
        off=(1-r)*760
        if r>0: c.save(); c.translate(-off,0); piattaforma(c,530,y+14,s*1.02,th,t); c.restore()
        palazzo(c,530,y-135*u*(1-.80*r),s,th,t)
        if i==3:
            for q in(-1,1): martinetto(c,530+q*300,1400,.92,t,q,q); operaio(c,530+q*400,1440,.56,t,-q,q)
            if t>T(2,2): freccia(c,530,1290,430,112,2.7,.5,ease((t-T(2,2))/1.2)); 
        else:
            x=lerp(-60,1000,e/d*1.0); c.rectangle(0,1330,1080,90); col(c,'#8f7a58'); c.fill(); lumaca(c,x,1420,1.05,t)
            for z in range(3): c.move_to(x-170-z*44,1350+z*24); c.line_to(x-240-z*50,1350+z*24); st(c,8,'#ffffff')
    if i in(5,6):
        citta(c,t); th=.30+.115*(t-TA[5]); y=1130; terra(c,1290,'#a5703f','#6b4526'); c.move_to(0,1290); c.line_to(1080,1290); st(c,9)
        for n,(k,x0) in enumerate((('#ffd23c',150),('#5bb4ea',330),('#e2464f',900))):
            q=(-70,0,70)[n]; bx,by=proj((-150,20,150)[n],140,20,th,530,y,.95); tubo(c,((x0,1420),(x0,1370+20*math.sin(t*2+n)),(bx+(x0-bx)*.7,1290),(bx,by)),k,24)
        for n,(tx,x0,k) in enumerate((('LUCE',150,'#ffd23c'),('ACQUA',330,'#5bb4ea'),('TELEFONI',880,'#e2464f'))):
            p=1. if i==6 else back((t-(T(3,0)+n*.35))/.2); c.save(); c.translate((170,390,860)[n],1404); c.scale(max(p,.01),max(p,.01)); font(c,'Inter ExtraBold',46); w=wid(c,tx)+44; rr(c,-w/2,-40,w,70,16); f_(c,'#fff6df',7); txt(c,tx,0,12,46,INK); c.restore()
        piattaforma(c,530,y+12,.97,th,t); palazzo(c,530,y-10,.95,th,t)
        a=proj(0,140,30,th,530,y,.95); b=proj(0,520,-6,th*.9,530,y+30,.95)
        if i==6:
            for w,h in((74,INK),(56,'#d9b27a')): c.move_to(*a); c.line_to(*b); st(c,w,h)
            for n in range(9): u=n/8; X,Y=lerp(a[0],b[0],u),lerp(a[1],b[1],u); c.move_to(X-24,Y); c.line_to(X+24,Y); st(c,4,'#8a5a33')
            for n in range(2): u=((t*.22)+n/2)%1; X,Y=lerp(b[0],a[0],u),lerp(b[1],a[1],u); gente(c,X,Y+10,.24*lerp(1.15,.85,u),t*2+n,n,('#4f7fd0','#c46aa0','#3f9c8f')[n],(.2,.2),bocca=-2)
    if i in(7,8):
        dentro=i==8; grad(c,0,1330,('#e8c79a','#f0d8b2','#f7e8cc')); grad(c,1330,1960,('#8a5a33','#5d3a20'))
        # finestra: la citta' scorre
        c.save(); rr(c,150,440,780,560,14); c.clip(); c.translate(0,-60); citta(c,t,dx=(t-TA[7])*230,y=960); c.restore(); rr(c,150,440,780,560,14); st(c,34,'#fff6df'); rr(c,150,440,780,560,14); st(c,8); c.move_to(540,440); c.line_to(540,1000); st(c,18,'#fff6df')
        if i==7:
            n=min(31,1+int(e/ max(.1,d*.75)*31)); c.save(); c.translate(735,690); c.scale(.82,.82); rr(c,-190,-190,380,390,20); f_(c,'#ffffff',12); rr(c,-190,-190,380,100,20); f_(c,'#d8323c',10); txt(c,'GIORNO',0,-118,64); txt(c,str(n),0,128,220,INK); c.restore()
        telefonista(c,400,1720,.98,t,.4*abs(math.sin(t*9)) if t<T(4,2) else (.0),occ='n' if t<T(4,2)+.5 else 'g',gx=.3 if t<T(4,2)+.5 else 1,gy=0 if t<T(4,2)+.5 else -.7,br=(.95,.15))
        c.rectangle(-20,1330,1120,640); f_(c,'#7a4a2b',12); c.rectangle(-20,1330,1120,44); f_(c,'#9a623a',10)
        c.save(); c.translate(800,1330); rr(c,-90,-70,180,70,20); f_(c,'#2b2738',9); rr(c,-112,-116,224,46,20); f_(c,'#2b2738',9); c.restore()
        if t>T(4,2)+.5: txt(c,'?',690,900,190*back((t-T(4,2)-.5)/.2),Yl,st=INK,sw=26)
    if i==9:
        c.save(); grad(c,0,800,('#6db7e8','#b9e2f5','#f3fbff')); terra(c,790); c.move_to(0,790); c.line_to(1080,790); st(c,10,'#5f8f3a'); st(c,1)
        z=.94+.012*e; c.translate(540,1130); c.scale(z,z); c.translate(-540,-1130); c.save(); c.translate(540,1130); c.scale(1.35,.62); c.arc(0,0,400,0,7); c.restore(); f_(c,'#4a2d18',10)
        gigante(c,985,1130,.86,-math.pi/2,t=t); c.restore(); pala(c,150,860,.4,1.0)
    c.restore()
    if i==0: titolo2(c,['11.000 TONNELLATE'],300,96,1,[Yl]) if t<T(0,1) else titolo2(c,['E STA GIRANDO!'] if t<T(0,2) else ['600 PERSONE DENTRO'],300,104,back((t-T(0,1))/.2) if t<T(0,2) else back((t-T(0,2))/.2),[Yl])
    if i==1: titolo2(c,['INDIANAPOLIS, 1930'],300,92,1,['#ffffff'])
    if i==2: titolo2(c,['VIETATO SPEGNERE'],300,100,1,[Yl])
    if i==3: titolo2(c,['SU!'] if t<T(2,1) else ['SUI RULLI…'] if t<T(2,2) else ['GIRA DI 90°!'],300,116,1,[Yl])
    if i==4: titolo2(c,['40 CM ALL\'ORA'],300,116,back(e/.2),[Yl])
    if i==5: titolo2(c,['TUTTO ATTACCATO'],300,100,1,['#ffffff'])
    if i==6: titolo2(c,["ANCHE L'INGRESSO GIRA"],300,92,1,['#ffffff'])
    if i==7: titolo2(c,['ARRIVATO!'],300,110,1,[Yl]) if e>d*.75 else None
    if i==9: titolo2(c,['DOMANI'],300,130,1,[Yl]) if t<T(5,2) else titolo2(c,['IL FALSO','DI UN FALSO'],300,104,back((t-T(5,2))/.2),['#ffffff',Yl])
eff=[(.05,'thud'),(T(0,1),'whoosh'),(T(0,2),'pop'),(T(0,3),'pop'),(TA[1],'whoosh'),(T(1,1),'whoosh'),(TA[2],'ding'),(TA[2]+.5,'ding'),(TA[2]+1.0,'ding'),(TA[3]+.35,'thud'),(T(2,1),'whoosh'),(T(2,1)+.45,'thud'),(T(2,2),'whoosh'),(TA[4],'pop'),(T(3,0),'pop'),(T(3,0)+.35,'pop'),(T(3,0)+.7,'pop'),(TA[6],'whoosh')]+[(TA[7]+n*.12,'tick') for n in range(8)]+[(T(4,2)+.5,'pop'),(TA[9],'thud'),(T(5,2),'ding')]
KS={'undicimila','tonnellate','girando','600','1930','telefoni','spegnere','sollevano','rulli…','90','gradi','40','centimetri','luce','acqua','apposta','insieme','mese','niente','domani','gigante','pietra…','falso','lavorano','allungati'}
_cap=serie.captions; serie.captions=lambda c,G,t,x,y,s,m,acc,ks:_cap(c,G,t,520,1510,s,m,acc,ks)
serie.firma=lambda *a:None
if __name__=='__main__':
    X=[]
    for n in range(10): b=TA[n+1] if n<9 else FIN; X+=[TA[n]*.7+b*.3,TA[n]*.2+b*.8]
    X[0]=.02; monta('palazzo',draw,vo,eff,'Running Errands',4,X+[T(0,2)+.5,T(2,1)+.5,T(5,2)+.5,FIN-.2],KS)
