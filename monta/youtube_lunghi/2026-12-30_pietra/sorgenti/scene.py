from scene1 import *
try:
    from scene2 import *
except ImportError as e_: print('senza scene2',e_)
SC.sort(key=lambda x:x[0])
def quadro(c,t):
    k=max(i for i,(q,_) in enumerate(SC) if q<=t+1e-6); q,f=SC[k]; c.save(); f(c,t,t-q); c.restore()
    c.new_path()
def fotogramma(i):
    S=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(S); quadro(c,i/25); S.flush(); return np.frombuffer(S.get_data(),np.uint8).reshape(H,W,4)[:,:,:3]
