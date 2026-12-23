import torch,cv2,numpy as np,sys
import torch.nn as nn,torch.nn.functional as F
class RDB(nn.Module):
    def __init__(s,n=64,g=32):
        super().__init__()
        for i in range(1,6):setattr(s,f'conv{i}',nn.Conv2d(n+(i-1)*g,g if i<5 else n,3,1,1))
    def forward(s,x):
        o=[x]
        for i in range(1,5):o.append(F.leaky_relu(getattr(s,f'conv{i}')(torch.cat(o,1)),.2))
        return s.conv5(torch.cat(o,1))*.2+x
class RRDB(nn.Module):
    def __init__(s):super().__init__();s.rdb1=RDB();s.rdb2=RDB();s.rdb3=RDB()
    def forward(s,x):return s.rdb3(s.rdb2(s.rdb1(x)))*.2+x
class Net(nn.Module):
    def __init__(s,nb=6):
        super().__init__();c=lambda a,b:nn.Conv2d(a,b,3,1,1);s.conv_first=c(3,64);s.body=nn.Sequential(*[RRDB() for _ in range(nb)]);s.conv_body=c(64,64);s.conv_up1=c(64,64);s.conv_up2=c(64,64);s.conv_hr=c(64,64);s.conv_last=c(64,3)
    def forward(s,x):
        f=s.conv_first(x);f=f+s.conv_body(s.body(f));l=lambda t:F.leaky_relu(t,.2);f=l(s.conv_up1(F.interpolate(f,scale_factor=2)));f=l(s.conv_up2(F.interpolate(f,scale_factor=2)));return s.conv_last(l(s.conv_hr(f)))
net=Net();net.load_state_dict(torch.load('/tmp/mod/RealESRGAN_x4plus_anime_6B.pth',map_location='cpu')['params_ema']);net.eval()
@torch.inference_mode()
def su(bgr,t=192,p=10):
    x=torch.from_numpy(bgr[...,::-1].copy()).permute(2,0,1)[None].float()/255;H,W=x.shape[2:];o=torch.zeros(1,3,H*4,W*4)
    for y in range(0,H,t):
        for z in range(0,W,t):
            y0,z0=max(0,y-p),max(0,z-p);y1,z1=min(H,y+t+p),min(W,z+t+p);r=net(x[:,:,y0:y1,z0:z1]);a,b=min(t,H-y),min(t,W-z);o[:,:,y*4:(y+a)*4,z*4:(z+b)*4]=r[:,:,(y-y0)*4:(y-y0+a)*4,(z-z0)*4:(z-z0+b)*4]
    return (o[0].clamp(0,1).permute(1,2,0).numpy()[...,::-1]*255).round().astype(np.uint8)
