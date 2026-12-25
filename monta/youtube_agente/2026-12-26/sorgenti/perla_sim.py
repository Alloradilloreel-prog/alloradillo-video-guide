"""Fisica: palline che rompono il muro davanti a un quadro. Il mattone d'oro cede solo per ultimo. Cerca il seme migliore."""
import math,random,json,sys,os
from multiprocessing import Pool
NX,NY=9,10; X0,Y0,W,H=90,400,900,1066; BW,BH=W/NX,H/NY; ORO=(5,5); R=21; AX0,AX1,AY0,AY1=30,1050,335,1532; DT=1/240
MOLT={(1,1),(7,2),(2,7),(6,8)}      # mattoni con la stella: nasce un'altra pallina
def sim(seed,trac=False):
    r=random.Random(seed); a=r.uniform(-.9,.9); V=1050
    B=[[540+r.uniform(-60,60),AY1-R-4,V*math.sin(a),-V*math.cos(a),0.]]; m={(i,j) for i in range(NX) for j in range(NY)}; rotti=[]; botte=[]; tr=[]; nn=0
    t=0.
    while t<13.6 and m:
        sp=V*(1+.4*min(1,t/6)+.55*min(1,max(0,t-6)/4))
        nuove=[]
        for k,b in enumerate(B):
            q=sp*DT/math.hypot(b[2],b[3]); 
            for ax in(0,1):
                b[ax]+=b[2+ax]*q; hit=0
                lo,hi=((AX0,AX1),(AY0,AY1))[ax]
                if b[ax]<lo+R or b[ax]>hi-R:
                    b[ax]=min(max(b[ax],lo+R),hi-R); b[2+ax]*=-1; an=r.uniform(-.16,.16); c,s=math.cos(an),math.sin(an); b[2],b[3]=b[2]*c-b[3]*s,b[2]*s+b[3]*c
                    if abs(b[3])<.22*V: b[3]=math.copysign(.3*V,b[3])
                    if abs(b[2])<.16*V: b[2]=math.copysign(.22*V,b[2])
                    if ax==0 and (b[0]<200)!=(b[2]>0): b[2]*=-1
                    if ax==1 and (b[1]<800)!=(b[3]>0): b[3]*=-1
                    continue
                i0,i1=int((b[0]-R-X0)//BW),int((b[0]+R-X0)//BW); j0,j1=int((b[1]-R-Y0)//BH),int((b[1]+R-Y0)//BH)
                for i in range(i0,i1+1):
                    for j in range(j0,j1+1):
                        if (i,j) in m and not hit:
                            cx=min(max(b[0],X0+i*BW),X0+(i+1)*BW); cy=min(max(b[1],Y0+j*BH),Y0+(j+1)*BH)
                            if (b[0]-cx)**2+(b[1]-cy)**2<R*R:
                                hit=1
                                if (i,j)==ORO and len(m)>1: botte.append((round(t,3),b[0],b[1]))
                                else:
                                    m.discard((i,j)); rotti.append((round(t,3),i,j,round(b[2]),round(b[3])))
                                    if (i,j) in MOLT: nuove.append([b[0],b[1],-b[2]+r.uniform(-300,300),b[3]+r.uniform(-200,200),t])
                if hit: b[ax]-=b[2+ax]*q; b[2+ax]*=-1
        B+=nuove; t+=DT; nn+=1
        if trac and nn%8==0: tr.append([(round(b[0],1),round(b[1],1)) for b in B])
    if trac: return dict(rotti=rotti,botte=botte,tr=tr,fine=t)
    if m: return None
    gap=rotti[-1][0]-rotti[-2][0]; f=[n for n,x in enumerate(rotti) if 2<=x[1]<=7 and 1<=x[2]<=5 and (x[1],x[2])!=ORO]
    return (sum(f)/len(f)+ (12 if .8<gap<1.7 else 0)+min(len(botte),8)-(8 if t<11 else 0), seed,round(t,2),round(gap,2),len(botte))
if __name__=='__main__':
    with Pool(2) as p: r=[x for x in p.map(sim,range(int(sys.argv[1])),20) if x]
    r.sort(reverse=True); print(len(r),r[:6]); d=sim(r[0][1],True); d['seme']=r[0][1]; json.dump(d,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'perla_sim.json'),'w'))
