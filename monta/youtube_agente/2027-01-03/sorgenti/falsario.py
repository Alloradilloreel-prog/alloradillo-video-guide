"""Han van Meegeren (1945), «L'ha fatto davvero» n. 1. Uso: python3 falsario.py s|r"""
import sys,os; _H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_H)
from comune04 import *
VAR=int(os.environ.get('VAR',0))
vo=Parlato(_H+'/voce_falsario',[
 ('a',["Dipinge un falso Vermeer|davanti alle guardie.","E gli deve|venire bene:","si gioca la vita."]),
 ('a',["Siamo ad Amsterdam,","nel 1945.","Han van Meegeren|è in carcere:","ha venduto|un Vermeer,","e il quadro|è finito nelle mani|di Göring,","il braccio destro|di Hitler."]),
 ('a',["Per chi vende|i tesori del Paese|ai nazisti","c'è la pena|di morte."]),
 ('a',["Van Meegeren|sta zitto|per settimane.","Poi sbotta:","«Non è|un Vermeer.","L'ho fatto io!»"]),
 ('b',["Gli credono?","Macché.","Vogliono una prova:","«Fanne un altro.»"]),
 ('b',["E lui lo dipinge,","con le guardie|alle spalle."]),
 ('b',["Così cambia|l'accusa:","da traditore","a falsario.","Lo condannano|a un anno|di carcere,","ma muore|prima di scontarlo."]),
 ('b',["E Göring?","Per avere|quel falso","aveva dato circa|duecento quadri.","Quelli sì, veri."]),
 ('b',["Secondo te|Van Meegeren era","un genio","o un imbroglione?"])],v=1.17,gap=.14,coda=1.0)
I,T=vo.I,vo.T; FIN=vo.dur
def scena(c,t,p,z=0):
    muro(c,fin=0); Z.asta(c,40,940,380,'nl',t,190,124)
    P_(c,470,1430,1.38,GA,t,gx=.6,gy=.5,occ='g',umore=2,mani=((-140,-200),(60,-190))); P_(c,850,1430,1.38,GB,t,gx=-.4,gy=.5,occ='g',umore=2,mani=((-60,-190),(140,-200)))
    cavalletto(c,680,1520,1.0,p,t); y=1000+math.sin(t*5)*70; x=470+math.sin(t*2.3)*16
    P_(c,230,1540,1.42,VM,t,gx=1.15,gy=.3,occ='g',umore=-1,mani=((-130,-170),((x-90-230)/1.42,(y-1540)/1.42))); pennello(c,x+20,y,.1)
    for q in range(3): u=(t*.9+q/3)%1; ell(c,140+q*90,880+u*130,9,13); fs(c,'#8fd0f0',5)
def draw(c,t):
    i=max(j for j in range(9) if t>=I(j)-(.05 if j else 1)); e=t-I(i); c.save(); entra(c,e+(0 if i else .4))
    if i==0:
        if VAR==0: z=1.12+.05*t/4; c.translate(500,1080); c.scale(z,z); c.translate(-500,-1080); scena(c,t,.62+.05*t)
        if VAR==1:
            muro(c,fin=0); P_(c,250,1330,1.5,GA,t,gx=.6,gy=.6,occ='g',umore=2); P_(c,830,1330,1.5,GB,t,gx=-.6,gy=.6,occ='g',umore=2); tela(c,540,1090,1.35,.5+.05*t,t,0); pennello(c,640+30*math.sin(t*5),1130+60*math.sin(t*3),2.6); linea(c,[(1100,1500),(900,1330),(770,1200)],90,VM['vk']); ell(c,765,1195,46,46); fs(c,'#f1c29a',9)
        if VAR==2:
            muro(c,fin=0); P_(c,190,1560,2.0,GA,t,gx=.9,occ='g',umore=2); P_(c,890,1560,2.0,GB,t,gx=-.9,occ='g',umore=2); P_(c,540,1760,2.1,VM,t,gx=.2,occ='g',umore=-1,mani=((-120,-200),(60,-330))); pennello(c,680,1070,.2)
    elif i==1:
        if t<T(1,1)+.95:
            grad(c,0,1200,('#7fb4d6','#dbe9ea')); r=random.Random(4); K=('#b5533c','#e0b765','#7a4a3a','#d9d2c0','#8a5a6a')
            for j in range(5):
                x=-30+j*228; h=520+(j*97)%190; c.rectangle(x,1200-h,218,h); fs(c,K[j],10); poly(c,[(x-6,1200-h),(x+30,1200-h-50),(x+60,1200-h-50),(x+70,1200-h-130),(x+148,1200-h-130),(x+158,1200-h-50),(x+188,1200-h-50),(x+224,1200-h)]); fs(c,K[j],10)
                for a in range(2):
                    for b in range(4): rr(c,x+34+a*92,1200-h+30+b*120,58,80,6); fs(c,'#cfe6ee',7)
            c.rectangle(-20,1200,1120,740); f_(c,'#4f8a9a',9); onde(c,t,1240,1900); c.save(); c.translate(540+30*math.sin(t),1420+8*math.sin(t*2)); poly(c,[(-260,-60),(260,-60),(200,50),(-200,50)]); forma(c,'#8a4a2f',11,20); rr(c,-90,-150,180,92,12); fs(c,'#fff6df',9); c.restore()
        elif t<T(1,3): muro(c); P_(c,540,1470,1.65,VM,t,umore=-1,gx=.5*math.sin(t*2),mani=((-150,-330),(150,-330))); sbarre(c)
        elif t<T(1,4): muro(c,'#7a5a4a','#4f3a36',0); p=pp(t,T(1,3)); P_(c,260,1500,1.4,VM,t,umore=1,gx=.6,mani=((-120,-170),(150,-350))); c.save(); c.translate(690,960); c.scale(p,p); tela(c,0,0,1.0,1,t); c.restore()
        else:
            muro(c,'#5a3038','#331c28',0); q=ease((t-T(1,4)-.3)/1.1); X=lerp(470,560,q); tela(c,X,980,1.12,1,t,rot=.05*math.sin(t*3))
            for s_,y in((1,860),(1,1130)): linea(c,[(1150,y+90),(X+270,y)],150,'#e8e6ee'); rr(c,X+230,y-72,70,150,16); f_(c,'#f4c542',9); [ (rr(c,X+120,y-58+j*34,130,32,16),f_(c,'#f1c29a',7)) for j in range(4)]
            for j in range(3): ell(c,940+j*50,1010+j*18,24,24); fs(c,'#f4c542',7)
    elif i==2:
        muro(c,'#3f3448','#241c30'); P_(c,210,1430,1.45,GA,t,gx=.7,umore=2); P_(c,870,1430,1.45,GB,t,gx=-.7,umore=2); P_(c,540,1480,1.5,VM,t,umore=-1,occ='g',gx=.4*math.sin(t*5),mani=((-60,-300),(60,-300)))
    elif i==3:
        b=T(3,1); muro(c)
        if t<b:
            P_(c,540,1560,1.5,VM,t,umore=0,gx=.6*math.sin(t*2),mani='dietro'); sbarre(c,y0=590,y1=1600)
            n=int((t-I(3))*13); c.save(); c.translate(790,720); c.rotate(.05); rr(c,-120,-110,240,230,16); f_(c,'#ffffff',10); c.rectangle(-120,-110,240,60); f_(c,'#d8323c',9); txt(c,str(1+n%30),0,85,120,INK); c.restore()
        else:
            u=out((t-b)/.25); P_(c,540,1560,1.5+.06*u,VM,t,umore=2,occ='g',mani=((-190,-470),(190,-470)),ditini=True,b=parla(t,vo,3,(T(3,2),vo.F(3)))); sbarre(c,y0=590,y1=1600)
    elif i==4:
        muro(c); m,n=T(4,1),T(4,3); P_(c,300,1430,1.5,GA,t,gx=.5,umore=2 if t>m else 0,mani=((-150,-190),(100,-200)) if t<n else ((-140,-200),(230,-330)),b=parla(t,vo,4,(n,vo.F(4)))); P_(c,800,1430,1.5,GB,t,gx=-.5 if t<n else -1,umore=2 if t>m else 0,mani=((-100,-200),(150,-190)) if t<n else ((-230,-330),(150,-190)),rot=0)
        if t>n: c.save(); p=pp(t,n); c.translate(550,900); c.scale(p,p); tela(c,0,0,.95,0,t,0,occ=0) if 0 else None; c.rectangle(-190,-230,380,460); f_(c,'#fff6df',11); c.rectangle(-166,-206,332,412); st(c,5,'#d8ccb0'); txt(c,'?',0,90,260,'#d8323c'); c.restore()
    elif i==5:
        z=1.06+.03*e; c.translate(620,1000); c.scale(z,z); c.translate(-620,-1000); scena(c,t,.25+.7*ease(e/(vo.F(5)-I(5)))) 
    elif i==6:
        a,f,l,d=T(6,1),T(6,2),T(6,3),T(6,4)
        if t<l: muro(c); P_(c,540,1470,1.6,VM,t,umore=-1 if t<f else 1,occ='g' if t<f else 'n',mani=((-150,-190),(150,-190)) if t<f else ((-180,-430),(180,-430)))
        elif t<d: muro(c); P_(c,540,1470,1.6,VM,t,umore=-1,mani=((-150,-330),(150,-330))); sbarre(c)
        else:
            muro(c,'#4a546c','#2f3750'); q=ease((t-d)/.8); rr(c,330,1110,420,46,16); f_(c,'#b07a45',10); [linea(c,[(x,1150),(x,1390)],24,'#b07a45') for x in(370,710)]
            c.save(); c.translate(540,1096); linea(c,[(-90,-6),(60,-6)],14,'#c98a4a'); ell(c,88,-8,30,15); fs(c,'#2f5fa8',7); c.restore(); alone=C.LinearGradient(390,470,540,1500); alone.add_color_stop_rgba(0,1,.96,.8,.5*q); alone.add_color_stop_rgba(1,1,.96,.8,0); poly(c,[(390,740),(690,740),(900,1500),(180,1500)]); c.set_source(alone); c.fill()
            sbarre(c)
    elif i==7:
        q,n,v=T(7,1),T(7,2),T(7,3); muro(c,'#6a4a4a','#3a2830',0)
        for j in range(64):
            u=out((t-n-j*.018)/.4)
            if u>0: x,y=470+(j%8)*70,1390-(j//8)*92; r=random.Random(j); c.save(); c.translate(lerp(1300,x,u),lerp(300,y,u)); c.rotate(r.uniform(-.05,.05)); c.rectangle(-32,-42,64,84); f_(c,'#d8a83a',5); c.rectangle(-22,-32,44,64); fs(c,('#5f8fb8','#7fae66','#a8553a','#d9c08a','#4f6f9a','#8a5a7a')[r.randrange(6)],3); ell(c,r.uniform(-8,8),r.uniform(-6,10),9,12); fs(c,('#f1d8a8','#ffffff','#2f3b58')[j%3],0); c.restore()
        tela(c,250,1010,.72+.02*math.sin(t*4),1,t); 
        if t>q: timbro(c,'FALSO',250,1010,96,t,q)
        if t>v: timbro(c,'VERI',720,1080,190,t,v,'#2a8a4f')
    else:
        g,m=T(8,1),T(8,2); grad(c,0,1920,('#ffd98a','#f0a24a')) if t<g else (grad(c,0,1920,('#ffd98a','#f0a24a')),c.rectangle(-20,840,1120,1200),col(c,'#5a4a8a'),c.fill())
        P_(c,540,1290,1.2,VM,t,umore=1,gx=math.sin(t*2)*.8,mani=((-190,-420),(190,-420)),ditini=True)
        AB(c,520,400,'A','UN GENIO','',pp(t,g),'#2a8a4f') if t>g else None
        AB(c,520,1300,'B','UN IMBROGLIONE','',pp(t,m),'#d8323c') if t>m else None
    c.restore()
    if i==0:
        titolo2(c,[['SE SBAGLIA','È FINITO'],['CHI LO','CONTROLLA?'],['ARTISTA','O TRADITORE?']][VAR],300,104,1,['#ffffff',Yl]); serie_tag(c,"L'HA FATTO DAVVERO · 1",120)
    if i==1:
        if t<T(1,1)+.95: titolo2(c,['1945'],310,180,1,[Yl])
        elif t<T(1,3): tit(c,t,T(1,1)+.95,['HAN VAN','MEEGEREN'],['#ffffff',Yl],104)
        elif t<T(1,4): tit(c,t,T(1,3),['«UN VERMEER»'],[Yl],110)
        else: tit(c,t,T(1,4),['FINITO','A GÖRING'],['#ffffff',Ro],116)
    if i==2 and t>T(2,1): timbro(c,'PENA DI MORTE',520,360,98,t,T(2,1))
    if i==3:
        if t<T(3,1): tit(c,t,I(3),['MUTO'],[Yl],150)
        elif t>T(3,2): fumo(c,"L'HO FATTO IO!" if t>T(3,3) else 'NON È UN VERMEER',530,340,540,600,t,T(3,3) if t>T(3,3) else T(3,2),1e9,84,860)
    if i==4: tit(c,t,I(4),['GLI CREDONO?'],['#ffffff'],112) if t<T(4,1) else timbro(c,'NO',530,370,190,t,T(4,1)) if t<T(4,3) else tit(c,t,T(4,3),['FANNE','UN ALTRO'],['#ffffff',Yl],120)
    if i==5: tit(c,t,I(5),['E LUI DIPINGE'],[Yl],104)
    if i==6:
        if T(6,1)<t<T(6,2): timbro(c,'TRADITORE',530,370,130,t,T(6,1))
        elif T(6,2)<=t<T(6,3): timbro(c,'FALSARIO',530,370,140,t,T(6,2),'#2f6fc0')
        elif t>=T(6,3): tit(c,t,T(6,3),['1 ANNO'],[Yl],160) if t<T(6,4) else None
    if i==7: tit(c,t,I(7),['E GÖRING?'],['#ffffff'],130) if t<T(7,2) else tit(c,t,T(7,2),['200 QUADRI,','O GIÙ DI LÌ'],[Yl,'#ffffff'],116)
    if i==8: tit(c,t,I(8)+.02,['TU CHE DICI?'],[Yl],112) if t<T(8,1) else None
eff=[(T(1,2),'thud'),(T(1,3),'pop'),(T(1,4)+.3,'whoosh'),(T(2,1),'thud'),(T(3,1),'pop'),(T(4,1),'thud'),(T(4,3),'pop'),(T(6,1),'thud'),(T(6,2),'thud'),(T(6,3),'pop'),(T(7,1),'thud'),(T(7,3),'thud'),(T(8,1),'pop'),(T(8,2),'pop')]+[(T(7,2)+j*.09,'tick') for j in range(12)]
if __name__=='__main__':
    cornice('falsario',draw,vo,eff,'Mas Cafe',3,[.02,2.4,T(1,0)+.5,T(1,2)+.4,T(1,3)+.6,T(1,4)+1.5,T(2,1)+.5,I(3)+.8,T(3,2)+.4,T(3,3)+.5,T(4,1)+.4,T(4,3)+.6,I(5)+1.4,T(6,1)+.4,T(6,2)+.5,T(6,3)+.7,T(6,4)+.9,T(7,1)+.4,T(7,2)+1.6,T(7,3)+.6,I(8)+.6,T(8,1)+.4,T(8,2)+.6,FIN-.2],{'falso','vermeer','vita','göring','nazisti','morte','macché','prova','altro','traditore','falsario','veri','genio','imbroglione','duecento','1945'})
