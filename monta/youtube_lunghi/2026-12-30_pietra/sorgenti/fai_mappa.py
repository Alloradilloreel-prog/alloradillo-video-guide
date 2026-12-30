import json,math
T=json.load(open('wa/package/countries-10m.json'));s,tr=T['transform']['scale'],T['transform']['translate'];A=[]
for a in T['arcs']:
    x=y=0;o=[]
    for dx,dy in a: x+=dx;y+=dy;o.append((x*s[0]+tr[0],y*s[1]+tr[1]))
    A.append(o)
def ring(r):
    o=[]
    for i in r:
        p=A[i] if i>=0 else A[~i][::-1]; o+=p if not o else p[1:]
    return o
def semp(p,e):
    if len(p)<3:return p
    (x0,y0),(x1,y1)=p[0],p[-1];L=math.hypot(x1-x0,y1-y0) or 1e-9;m,k=0,0
    for i in range(1,len(p)-1):
        d=abs((x1-x0)*(y0-p[i][1])-(x0-p[i][0])*(y1-y0))/L if L>1e-6 else math.hypot(p[i][0]-x0,p[i][1]-y0)
        if d>m:m,k=d,i
    return semp(p[:k+1],e)[:-1]+semp(p[k:],e) if m>e else [p[0],p[-1]]
import sys;sys.setrecursionlimit(9999)
O={}
for g in T['objects']['countries']['geometries']:
    n=g['properties']['name'];P=[g['arcs']] if g['type']=='Polygon' else g.get('arcs',[])
    for q in P:
        r=ring(q[0]);xs=[a for a,_ in r];ys=[b for _,b in r]
        if max(xs)<-12 or min(xs)>32 or max(ys)<34 or min(ys)>63 or (max(xs)-min(xs))*(max(ys)-min(ys))<.05:continue
        O.setdefault(n,[]).append([(round(a,3),round(b,3)) for a,b in semp(r,.012)])
json.dump(O,open('europa.json','w'));print(sorted(O),sum(len(r) for v in O.values() for r in v))
