"""Befana di Andrea (Gemini, 30/12): ritagli a 4x, corpo senza piedi, bocche, volo con le scarpe nuove."""
import cv2,numpy as np
from PIL import Image,ImageDraw
im=cv2.imread('befana_g4.png');bg=np.median(im[:100].reshape(-1,3),0);d=np.abs(im.astype(int)-bg).sum(2)
_,lab=cv2.connectedComponents((d<24).astype(np.uint8),connectivity=4);ext=np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]);ext=ext[ext>0];fg=(~np.isin(lab,ext)).astype(np.uint8)
c,l2,st,_=cv2.connectedComponentsWithStats((d<16).astype(np.uint8),connectivity=4)
for i in range(1,c):
    x,y,w,h,a=st[i]
    if a>1500 and y<1900:fg[l2==i]=0
fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
def taglia(b,nome,maschera=None):
    x,y,w,h=[int(q*4) for q in b];p=10;x-=p;y-=p;w+=2*p;h+=2*p;x=max(0,x);y=max(0,y);a=fg[y:y+h,x:x+w].copy()
    n,l,s,_=cv2.connectedComponentsWithStats(cv2.dilate(a,np.ones((7,7),np.uint8)));k=1+np.argmax(s[1:,4]);a[l!=k]=0
    if maschera is not None:a[maschera[y:y+h,x:x+w]>0]=0
    al=cv2.GaussianBlur(cv2.erode(a*255,np.ones((5,5),np.uint8)),(5,5),0);o=np.dstack([im[y:y+h,x:x+w],al]);cv2.imwrite(f't/{nome}.png',o);print(nome,o.shape);return x,y
# corpo di fronte: via i piedi sotto l'orlo (la scopa resta)
m=np.zeros(im.shape[:2],np.uint8);m[int(413.5*4):,int(203*4):]=1
X,Y=taglia((126,40,252,435),'bf_corpo_0',m)
def bocche(base,cx,cy,w,r=0,pelle=(0,34),sp=1.0,nome=None):
    b=Image.open(f't/{base}.png').convert('RGBA');nome=nome or base
    sk=b.getpixel((int(cx+pelle[0]),int(cy+pelle[1])))[:3]+(255,)
    for k,(ww,h) in enumerate(((.74,.20),(.88,.46)),1):
        s=3;W=int(w*2*s);H=int(w*1.7*s);q=Image.new('RGBA',(W,H),(0,0,0,0));D=ImageDraw.Draw(q);xx=W/2;yy=H/2;D.ellipse([xx-w*.60*s,yy-w*.15*s,xx+w*.60*s,yy+w*.17*s],fill=sk)
        a=w*ww*s/2;hh=w*h*s;box=[xx-a,yy-hh*.5,xx+a,yy+hh*.9];o=5*s*sp;D.ellipse([box[0]-o,box[1]-o,box[2]+o,box[3]+o],fill=(43,30,24,255));D.ellipse(box,fill=(96,34,34,255))
        mk=Image.new('L',(W,H),0);ImageDraw.Draw(mk).ellipse(box,fill=255);t=Image.new('RGBA',(W,H),(0,0,0,0));td=ImageDraw.Draw(t);td.rectangle([xx-a*.35,box[1],xx+a*.12,box[1]+hh*.40],fill=(240,232,212,255))
        if k==2:td.ellipse([xx-a*.6,yy+hh*.32,xx+a*.6,yy+hh*1.3],fill=(184,92,86,255))
        q.paste(t,(0,0),Image.composite(t.getchannel('A'),Image.new('L',(W,H),0),mk));q=q.rotate(r,resample=Image.BICUBIC).resize((W//s,H//s),Image.LANCZOS)
        z=b.copy();z.alpha_composite(q,(int(cx-q.width/2),int(cy-q.height/2)));z.save(f't/{nome}_{k}.png')
Image.open('t/bf_corpo_0.png').save('t/bf_corpo.png')
bocche('bf_corpo',281.5*4-X,123*4-Y,62,pelle=(0,30),sp=.6)
for b,n in(((195,502,247,233),'bfv1'),((544,501,222,237),'bfv2'),((920,498,229,240),'bfv3')):
    x,y=taglia(b,n);Image.open(f't/{n}.png').save(f't/{n}_0.png');print(n,x,y)
    if n=='bfv1':bocche('bfv1',318*4-x,636*4-y,150,pelle=(0,64),nome='bfv1')
    if n=='bfv3':bocche('bfv3',1000*4-x,633*4-y,150,r=8,pelle=(30,66),nome='bfv3')
    if n=='bfv2':bocche('bfv2',706*4-x,637*4-y,118,r=-4,pelle=(-10,60),nome='bfv2')
# volo: scarpe color senape al posto delle vecchie
taglia((825,65,456,387),'bf_volo')

o=cv2.imread('t/bf_volo.png',-1);m=np.zeros(o.shape[:2],np.uint8)
cv2.fillPoly(m,[np.array([(940,1360),(1000,1318),(1060,1345),(1115,1335),(1240,1480),(1235,1560),(940,1500)])],1);cv2.fillPoly(m,[np.array([(1395,1215),(1470,1165),(1510,1160),(1570,1190),(1620,1115),(1700,1130),(1700,1200),(1520,1390),(1440,1380),(1395,1240)])],1)
g=cv2.cvtColor(o[...,:3],cv2.COLOR_BGR2GRAY).astype(np.float32)/255;v=np.clip((g-.06)/.36,0,1.25)[...,None];col=np.array([38,140,214],np.float32)*v;ds=np.array([20,28,34],np.float32);n=np.where(v<.22,ds,np.clip(col,0,255))
mm=cv2.GaussianBlur(m.astype(np.float32),(5,5),0)[...,None];o[...,:3]=(o[...,:3]*(1-mm)+n*mm).astype(np.uint8);cv2.imwrite('t/bf_volo.png',o)
