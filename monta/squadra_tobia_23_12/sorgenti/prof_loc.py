import onnxruntime as o,cv2,numpy as np,glob
s=o.InferenceSession('/tmp/mod/depth_anything_v2_vits.onnx');I=s.get_inputs();print([(i.name,i.shape,i.type) for i in I])
def ultimo(n):return sorted(f for f in glob.glob('/home/claude/agenti-gemini/libri/delitti_arte/immagini/uscite/*/'+n+'*.png') if '__bn' not in f)[-1]
V={'galleria':'galleria_personaggi','sasso':'perche_tobia','panteon':'roma_R21','porta':'roma_R08','mercato':'firenze_F09','roma':'apertura_roma','firenze':'apertura_firenze','venezia':'apertura_venezia','sera':'venezia_V18','orafo':'firenze_F08','marmo':'firenze_F07','camerino':'roma_R14'}
if __name__=='__main__':
  for k,n in V.items():
    f=('/home/claude/agenti-gemini/libri/delitti_arte/immagini/uscite/013_camicia_blanka/galleria_personaggi__gemini-3-pro-image.png' if k=='galleria' else ultimo(n));b=cv2.imread(f);h,w=b.shape[:2];r=700/max(h,w);H,W=int(h*r)//14*14,int(w*r)//14*14
    x=cv2.resize(b,(W,H),interpolation=cv2.INTER_AREA)[...,::-1].astype(np.float32)/255;x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype(np.float32)
    try:d=s.run(None,{I[0].name:x})[0]
    except Exception as e:
        x=cv2.resize(x[0].transpose(1,2,0),(518,518)).transpose(2,0,1)[None];d=s.run(None,{I[0].name:x})[0]
    d=np.squeeze(d);d=(d-d.min())/(d.max()-d.min());d=(d*255).astype(np.uint8);d=cv2.dilate(d,np.ones((5,5),np.uint8));d=cv2.GaussianBlur(cv2.resize(d,(W,H)),(0,0),3.5);cv2.imwrite(f'sq/{k}_d.png',d);cv2.imwrite(f'sq/{k}.jpg',b,[1,93]);print(k,b.shape,f.split('/')[-2])
