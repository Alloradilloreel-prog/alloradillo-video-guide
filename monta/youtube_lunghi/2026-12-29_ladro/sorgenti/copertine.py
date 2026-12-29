"""Tre copertine 1280x720 (disegnate a 1920x1080)"""
import scene as S
from banco import *
def salva(n,f):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);f(c);s.flush();import cv2
    A=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,:3];cv2.imwrite(n,cv2.resize(np.ascontiguousarray(A),(1280,720),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,93])
def num(c,x,y,n,s=1.7): targa(c,x,y,n,s)
def grande(c,L,y,s,ks,x=960):
    for i,(T,k) in enumerate(zip(L,ks)): txt(c,T,x,y+i*s*1.02,s,k,f=ID,st=INK,sw=s*.2)
def A(c):   # tre sospettati a mani alzate, cornice vuota dietro
    grad(c,0,0,0,1080,[(0,'#f2b632'),(1,'#e88a2c')]);c.paint();c.save();c.translate(960,700)
    for q in range(20): c.move_to(0,0);c.arc(0,0,2000,q*PI/10,q*PI/10+PI/20);c.close_path();col(c,'#fff3c0',.25);c.fill()
    c.restore()
    for j,x in enumerate((360,960,1560)):
        c.save();c.translate(x,1500);c.scale(1.62,1.62);pers(c,S.A1[j],1.,mani=((-150,-445),(150,-445)),ditini=True,occ='g',umore=[0,1,-1][j],gx=[.8,0,-.8][j],bl=False);c.restore()
    c.rectangle(0,0,1920,250);col(c,NOTTE);c.fill();testo(c,'CHI MENTE?',960,196,210,G,f=ID)
    for j,x in enumerate((360,960,1560)): num(c,x,985,j+1,1.75)
def B(c):   # lo specchio
    c.save();c.translate(960,540);c.scale(1.12,1.12);c.translate(-985,-560);S.sfondo('11',S.bg11,c);S.specchio(c)
    for j,x in enumerate(S.X11):
        c.save();c.translate(x+S.DX,900);c.scale(.86,.86);S.schiena(c,S.A11[j],S.OG[j])
        if 0:
            c.save();c.translate(0,-178);alone(c,0,-40,240,'#fff2a0',.95);c.scale(1.38,1.38);S.statuetta(c);c.restore()
            for q in(-1,1): ell(c,q*66,-196,26,24);fs(c,'#f1c29a',7)
        c.restore()
    c.restore();c.rectangle(470,226,1250,480);st(c,10)
    for j,x in enumerate(S.X11): c.save();c.translate(x,1130);c.scale(1.12,1.12);pers(c,S.A11[j],1.,mani='dietro',gx=[.7,.7,-.7][j],umore=[1,0,0][j],bl=False);c.restore()
    c.restore();testo(c,'CHI È STATO?',960,205,185,G,f=ID,st=INK,sw=44)
    for j,x in enumerate((225,810,1392)): num(c,x,985,j+1,1.6)
def D(c):   # il capo e altri due, notte
    S.sfondo('15',S.bg15,c);col(c,'#2a2f7a',.25);c.paint()
    L=[S.A8[1],S.A8[0],S.A8[2]]
    c.save();c.translate(0,0)
    for j,x in enumerate((340,960,1580)):
        c.save();c.translate(x-90,1330);c.scale(1.45,1.45);pers(c,L[j],1.,mani=((-100,-330),(70,-330)),occ='g' if j==0 else 'n',gx=.6,umore=[-1,0,0][j],bl=False);c.restore()
        c.rectangle(x-290,850,580,300);fs(c,'#8a5426',12);S.candela(c,x+190,850,[430,190,170][j],j!=0);num(c,x-60,975,j+1,1.6)
    c.restore();testo(c,'CHI MENTE?',960,190,200,G,f=ID,st=INK,sw=46)
salva('cop_A.jpg',A);salva('cop_B.jpg',B);salva('cop_D.jpg',D)
