from disegni import *
import scene
def fin(fr,n):cv2.imwrite(f'cop{n}.jpg',cv2.resize(cv2.convertScaleAbs(fr,alpha=1.22,beta=-34),(1280,720),interpolation=cv2.INTER_AREA),[1,93])
ROS2=(230,40,30)
def ingr(fr,x,y,r,c,bordo=(255,226,40)):
    B=matita(vista('P',c).copy(),c,1.);k=2*r/W;im=cv2.warpAffine(B,np.float32([[1,0,x-960],[0,1,y-540]]),(W,H),borderMode=cv2.BORDER_REPLICATE);d=np.sqrt((xx-x)**2+(yy-y)**2)
    m=np.clip((r-d)/2,0,1)[...,None];fr=(fr*(1-m)+im*m).astype(np.uint8);k=np.clip((13-np.abs(d-r-8))/2,0,1)[...,None];return (fr*(1-k)+np.array(bordo[::-1])*k).astype(np.uint8)
def base(dx=0,w=5600,cy=2150):return cv2.convertScaleAbs(vista('P',(1920+dx,cy,w)),alpha=1.22,beta=8)
# 1: quadro riconoscibile a destra, lente sulla frase a sinistra, CHI E' STATO?
fr=np.clip(cv2.GaussianBlur(vista('P',(1900,800,3000)),(0,0),26)*.62,0,255).astype(np.uint8);q=cv2.convertScaleAbs(M['P'][1][OY//2:(OY+4300)//2,OX//2:(OX+QW-250)//2],alpha=1.25,beta=8);q=cv2.convertScaleAbs(vista('P',(1960,1900,3560)),alpha=1.2,beta=2)[:,300:1320];q=cv2.resize(M['P'][1][(OY+480)//2:(OY+3780)//2,(OX+640)//2:(OX+QW-420)//2],None,fx=.65,fy=.65,interpolation=cv2.INTER_AREA);q=cv2.convertScaleAbs(q,alpha=1.22,beta=2);attacca(fr,q,1470,545,930,0)
fr=ingr(fr,520,390,340,(1275,697,600));ellisse(fr,1143,72,150,42,1,rgb=(255,235,40),sp=13);freccia(fr,(872,300),(1085,135),1,rgb=(255,235,40),sp=24,curva=.12);posa(fr,testo('CHI È STATO?',126,wg=900,al='c',lar=3000),500,900,1,True);fin(fr,1)
# 2: solo volto grande + scritta a matita rossa sopra
fr=cv2.convertScaleAbs(vista('P',(1500,2550,2700)),alpha=1.28,beta=8);posa(fr,testo('PAZZO?',250,wg=900,al='c',col=(255,226,40)),600,220,1,True);posa(fr,testo('chi l’ha scritto?',118,wg=850,al='c'),600,420,1,True);fin(fr,2)
# 3: quadro intero largo, cerchio sul cielo, freccia
fr=base(-500,6000,2000);c=(1420,2000,6000);ellisse(fr,*pw((1050,712),c),190,62,1,rgb=(255,240,60),sp=16);freccia(fr,(180,560),pw((760,840),c),1,rgb=(255,240,60),sp=22,curva=.2);posa(fr,testo('CHI L’HA\nSCRITTO?',150,wg=900),30,640,1);fin(fr,3)
s=np.hstack([cv2.resize(cv2.imread(f'cop{i}.jpg'),(640,360),interpolation=cv2.INTER_AREA) for i in (1,2,3)]);cv2.imwrite('cops.jpg',s)
for i in (1,2,3):cv2.imwrite(f'cop{i}_320.jpg',cv2.resize(cv2.imread(f'cop{i}.jpg'),(320,180),interpolation=cv2.INTER_AREA),[1,92])
