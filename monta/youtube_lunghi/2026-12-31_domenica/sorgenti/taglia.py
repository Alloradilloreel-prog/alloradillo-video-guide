import json,subprocess,numpy as np,soundfile as sf
import os,shutil
def env(x,r):
    h=r//100;n=len(x)//h;return 20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-9)
def taglia(d,k,t1,t2):
    f=f'{d}/{k}.flac';o=f'{d}/{k}.orig.flac'
    if not os.path.exists(o): shutil.copy(f,o);shutil.copy(d+'/controllo.json',d+f'/c_{k}.orig')
    x,r=sf.read(o);e=env(x,r)
    def mini(t,w):
        i0=int((t-w)*100);i1=int((t+w)*100);s=np.convolve(e,np.ones(6)/6,'same');return (i0+np.argmin(s[i0:i1]))/100
    a=mini(*t1);b=mini(*t2);print(k,a,b,e[int(a*100)],e[int(b*100)])
    y=np.concatenate([x[:int(a*r)],np.zeros(int(.12*r)),x[int(b*r):]]);sf.write(f,y,r)
    c=json.load(open(d+'/controllo.json'));P=json.load(open(d+f'/c_{k}.orig'))[k]['parole'];q=b-a-.12
    c[k]['parole']=[[w,s,t] for w,s,t in P if t<=a+.15]+[[w,round(s-q,2),round(t-q,2)] for w,s,t in P if s>=b-.1]
    json.dump(c,open(d+'/controllo.json','w'),ensure_ascii=False);print([w for w,_,_ in c[k]['parole']][20:60])
taglia('v5','n_B2b',(10.6,.15),(12.2,.25)); taglia('v5','n_C2',(27.45,.25),(32.6,.3))
