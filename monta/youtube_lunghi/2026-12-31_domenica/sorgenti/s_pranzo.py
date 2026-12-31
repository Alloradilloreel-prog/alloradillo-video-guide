from s_casa import *
def nido(x,y,z,R,seme=1):
    r=random.Random(seme+int(x*50)); m=mat('#ecc96f',.45,coat=.3)
    for i in range(16): q=r.uniform(.35,1)*R; toro(x+r.uniform(-.12,.12)*R,y+r.uniform(-.12,.12)*R,z+(1-q/R)*R*.5+r.uniform(0,.02),q,.0135,m,(r.uniform(-16,16),r.uniform(-16,16),r.uniform(0,90)))
def pranzo(aldo=None,vuoto_=0):
    stanza('#b5563a',w=8,d=6,parato='#c9704e'); cielo('#ffe9cc',.35); tavolo(0,.2,2.9,1.5,.92,'#6b3d22',tov='#f2ead8')
    for x,y,r in((-1.95,.2,-90),(1.95,.2,90),(-.55,1.35,180),(.55,1.35,180)): sedia(x,y,r+180,seduta=0)
    pi=mat('#f6f2ea',.15,coat=1)
    for x,y in((-1.12,.2),(1.12,.2),(-.55,.6),(.55,.6)): cil(x,y,.935,.22,.025,pi,.27,.008); nido(x,y,.965,.17); sfera(x,y,1.05,.085,mat('#b5321e',.4,coat=.5,rum=30),(1,1,.5)); sfera(x+.02,y-.02,1.085,.03,mat('#3f7a3a',.5),(1.4,.8,.5)); cil(x+.0,y+(.3 if y<.4 else -.32),.935,.05,.13,mat('#cfe0e0',.05,alpha=.45,coat=1),.06,.005)
    cil(0,.1,.935,.09,.28,mat('#2f5a3a',.06,coat=1)); cil(0,.1,1.2,.035,.17,mat('#2f5a3a',.06,coat=1)); cil(-.02,-.25,.935,.24,.1,pi,.32,.02); nido(-.02,-.25,1.03,.26,3); sfera(-.02,-.25,1.17,.14,mat('#b5321e',.4,coat=.5,rum=30),(1,1,.5)); sfera(.02,-.28,1.235,.04,mat('#3f7a3a',.5),(1.5,.8,.5))
    cil(-.98,-.3,.935,.055,.12,mat('#f6f2ea',.2,coat=1),.045,.01); cil(-.98,-.3,1.05,.045,.03,mat('#c9ccd0',.15,metal=1))
    P('aldo',-1.85,.2,.1,62,**(aldo or dict(braccia=((-.36,-.42,.82),(.36,-.42,.82))))); P('rosa',1.85,.2,.1,-62,braccia=((-.36,-.42,.82),(.36,-.42,.82)),grem=None); P('carla',-.55,1.15,.1,4); P('paolo',.55,1.15,.42,-4)
    lampada(0,.2,2.75,'#e0963a',100); area(-1,-5,3.4,(0,.3,1),3,170,'#ffe6c8'); quadretto(-1.7,2.92,1.9,1.1,.8); quadretto(1.7,2.92,1.9,.8,1.0,kk='#d9a45a'); box(3.3,2.55,0,1.1,.6,1.9,mat('#5a3420',.4,legno=1.2,coat=.4),.04)
if __name__=='__main__':
    nuovo(); pranzo(); scatti([('pranzo_a',(0,-5.2,2.0),(0,.4,1.15),36,3.6),('pranzo_b',(.55,-2.5,1.6),(-1.75,.3,1.2),42,2.4)])
    nuovo(); pranzo(dict(braccia=((-.36,-.42,.82),(1.05,-1.05,.98)),bocca='o')); scatti([('pranzo_c',(1.55,-2.5,1.6),(-1.1,.2,1.15),40,2.6)]); nuovo(); pranzo(dict(braccia=((-.36,-.42,.82),(1.05,-1.05,.98)),bocca='n')); scatti([('pranzo_c2',(1.55,-2.5,1.6),(-1.1,.2,1.15),40,2.6,None,(.2,.45,.5,.85))])
    nuovo(); pranzo(); scatti([('pranzo_d',(-1.5,-2.0,1.6),(1.5,.3,1.2),42,2.4)])
    # il codice
    nuovo(); cielo('#ffe9cc',.3); box(0,0,-.1,8,6,.1,mat('#6b3d22',.35,legno=1.2,coat=.5),0); box(0,3.2,0,9,.1,6,mat('#5a3a2a',.9),0); box(0,0,0,2.7,1.85,.14,mat('#7a2a22',.5),.03); box(0,0,.05,2.55,1.72,.13,mat('#e8dcc0',.9),.01); quadro_tex('tx/civile.png',0,0,.185,2.5,1.7); spot(-1.6,-1.5,3.6,(.3,0,0),330,42,'#ffe2b8',.3); area(3,-2,2,(0,0,0),2,35,'#ffc890'); cil(-1.75,.5,0,.3,.05,'#b5653a'); 
    omino(1.75,.75,.0,-35,s=.8,**{k:v for k,v in FAM['rosa'].items()}); scatti([('codice',(-.05,-2.5,2.2),(.12,.05,.1),44,3.5),('codice_b',(.55,-1.55,1.35),(.62,.05,.17),50,2.6)])
    # valigie
    nuovo(); stanza('#c98a3e',w=7,d=5,parato='#e0ab5e'); cielo('#ffe9cc',.35); box(1.2,2.4,0,1.2,.12,2.4,mat('#5b3a22',.45,legno=1.2,coat=.4),.03); sfera(.75,2.3,1.15,.05,mat('#c9a24a',.2,metal=1)); area(-2.5,-4,4,(0,1,1),2.5,190,'#ffe0b4')
    def valigia(x,y,z,w,h,k,rot=0): p=vuoto(x,y,z,rot); m=mat(k,.55,coat=.2); box(0,0,0,w,.32,h,m,.07,None,p); [box(q*w*.28,0,-.005,.07,.34,h+.01,mat('#3a2216',.5),.01,None,p) for q in(-1,1)]; tubo([(-.13,0,h),(-.1,0,h+.1),(.1,0,h+.1),(.13,0,h)],.022,'#3a2216',p)
    valigia(.9,.75,0,1.0,.7,'#8a5230',-10); valigia(.95,.8,.7,.8,.5,'#a8432e',6); valigia(1.75,.5,0,.7,.95,'#4a5f6a',14); P('rosa',-.35,.8,0,10,braccia=((-.34,-.2,.55),(.5,-.1,.62)),bocca='t',grem=None); valigia(.18,.75,.12,.6,.42,'#c9983a',10) ; P('paolo',2.4,1.1,0,-20,bocca='o'); P('aldo',-1.6,1.3,0,24,bocca='s')
    scatti([('valigie',(.2,-4.6,1.6),(.3,.9,1.02),40,3)])
