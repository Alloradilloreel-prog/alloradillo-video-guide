import scene as S
from scene2 import *
import cv2
def salva(n,f):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);f(c);s.flush();A=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,:3];cv2.imwrite(n,cv2.resize(np.ascontiguousarray(A),(1280,720),interpolation=cv2.INTER_AREA),[1,93])
def lati(c,x,k1='#f4c542',k2='#5b8be0'):
    grad(c,0,0,0,1080,[(0,'#ffe27a'),(1,'#e9a22a')]); c.rectangle(-9,-9,x+9,1100); c.fill(); grad(c,0,0,0,1080,[(0,'#7fb0f5'),(1,'#2f5fc0')]); c.rectangle(x,-9,1940-x,1100); c.fill(); tratti(c,[(x,-20),(x,1100)],30)
def A(c):
    lati(c,1130); asta(c,130,560,470,'be',.4,330,220); asta(c,1500,560,470,'fr',.4,330,220); c.save(); pietra(c,1130,1075,2.55,1,occ='g',b=.7,umore=-1,gx=-.8,bl=False); spinge(c,470,1110,1.75,.3,occ='g',umore=-1,bl=False); c.restore()
    poly(c,[(1400,760),(1610,760),(1610,660),(1830,830),(1610,1000),(1610,900),(1400,900)]); fs(c,'#e2262f',18); poly(c,[(1410,770),(1600,770)],0); st(c,8,'#ff8a80'); txt(c,'?',1690,898,200,'#ffffff',f=ID)
def B(c):
    sfondo('eu',lambda k:mappa(k,V_EU,NA),c); c.save(); c.translate(-250,-60); c.scale(1.25,1.25); X,Y=V_EU(4.6,50.6); c.translate(980,520); c.scale(4.6,4.6); c.translate(-X,-Y); strada(c,V_EU,'Belgium'); c.set_line_width(12); col(c,'#ffffff'); c.stroke_preserve(); fs(c,G,4.5)
    for d in(-1,1): ell(c,X+d*13,Y-3,9.5,10.5); fs(c,'#ffffff',2.4); ell(c,X+d*13-3,Y+1,4,4.6); col(c,INK); c.fill()
    c.arc(X,Y+8,10,.3,PI-.3); st(c,3); c.restore(); contadino(c,300,1130,1.25,.5,umore=0,occ='g',gx=1,mani=((-160,-220),(200,-430))); txt(c,'OPS!',560,240,260,'#ffffff',f=ID,st=INK,sw=56)
def D(c):
    c.save(); c.scale(1.12,1.12); c.translate(-80,-60); bosco(c,960); c.restore(); alone(c,1300,600,900,'#fff6cf',.5); c.save(); c.translate(560,1240); c.rotate(-.05); cartone(c,0,0,1.75,.5); c.restore(); pietra(c,1390,1075,2.75,1,occ='s',umore=0,gx=-.9,bl=False)
    for w,k in((74,INK),(46,'#e2262f')): c.move_to(280,360); c.line_to(860,980); c.move_to(860,360); c.line_to(280,980); st(c,w,k)
    txt(c,'INNOCENTE?',960,205,205,G,f=ID,st=INK,sw=52)
salva('cop_A.jpg',A);salva('cop_B.jpg',B);salva('cop_D.jpg',D)
