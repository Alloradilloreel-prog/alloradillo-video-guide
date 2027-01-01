from s_cantiere import *
def ordine(n=0):
    cantiere(argani=8); box(0,-7.7,0,1.5,1.2,.7,legno(),.03); p=bandit(0,-7.8,.7); guardia(-1.5,-7.7); guardia(1.5,-7.7); r=R_(5)
    for j in range(2):
        for i in range(8): operaio(-3.3+i*.95+(j%2)*.4,-10.4-j*.8,180+r.uniform(-12,12),i*3+j,testa=(-12,0),nocap=1)
if __name__=='__main__':
    ordine(); scatti([('ordine',(1.6,-13.8,2.2),(0,-7.6,1.75),38,3.2),('ordine_b',(-.9,-10.6,1.85),(0,-7.8,1.9),46,2.4)])
    # non si sputa
    cantiere(argani=8); p=omino(0,-9,0,8,vest='#c9983a',vest2='#3f6a5a',capk='#5a3218',bocca='n',braccia=((-.34,-.05,.5),(.1,-.42,1.16))); [sfera(q*.17,-.19,1.27,.12,mat('#e08a6a',.45),(1,.8,1),p) for q in(-1,1)]; guardia(1.05,-8.85,rot=-48,bocca='t',testa=(4,0)); operaio(-1.15,-8.6,24,3,nocap=1,bocca='o')
    scatti([('sputo',(-.1,-12.2,1.5),(.15,-9,1.15),46,2.6)])
    # zitti: fila di facce
    cantiere(argani=8); folla(-4,4,-9.6,-8,22,seme=4,rot=0,bocca='n'); scatti([('zitti',(0,-13.4,1.7),(0,-9,1.0),42,3)])
    # tromba e campana da vicino
    cantiere(argani=8); trombettiere(0,-8.4,rot=24); scatti([('tromba_f',(-2.1,-11.5,1.3),(0,-8.5,1.5),42,2.8)])
    # di traverso (come finirebbe)
    nuovo(); luce('sera'); terra(); castello(camp=1); p=obelisco(0,0,1.0,vest=1); p.rotation_euler=(math.radians(-5),math.radians(13),0); base(h=1.0); appeso(1.0)
    basilica(-15,18); case_intorno(24,8,-6); r=R_(6)
    for i,(x,y,a) in enumerate(((-2.6,-4.6,200),(-1.,-5.6,170),(1.1,-5.2,150),(2.9,-4.4,140),(4.2,-5.6,130),(-4.1,-5.8,215))): operaio(x,y,a+180,i*4+1,braccia=((-.42,-.1,1.55),(.42,-.1,1.55)),bocca='o')
    scatti([('traverso',(1.2,-13.5,1.5),(.3,0,4.6),27,5),('traverso_b',(-2.,-9.3,1.5),(.3,-3.4,1.9),36,3)])
