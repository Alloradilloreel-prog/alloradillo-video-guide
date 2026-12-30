from PIL import Image,ImageDraw
T='/home/claude/befana/t/'
M={'ada_v2':(243,470,120,6),'ada_v4':(236,494,112,14),'blanka_v1':(358,484,84,0),'blanka_v4':(277,496,72,-2),'tobia_v1':(355,566,92,0)}
for n,(cx,cy,w,r) in M.items():
    base=Image.open(T+n+'.png').convert('RGBA'); base.save(T+n+'_0.png'); sk=base.getpixel((cx,cy+(26 if 'tobia' not in n else 22)))
    for k,(ww,h) in enumerate(((.72,16),(.86,38)),1):
        s=4; W=int(w*1.5*s);H=110*s; m=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(m); X=W/2;Y=H/2
        d.ellipse([X-w*.62*s,Y-13*s,X+w*.62*s,Y+13*s],fill=sk)
        a=w*ww*s/2; hh=h*s
        box=[X-a,Y-hh*.55,X+a,Y+hh*.9]
        d.ellipse([box[0]-5*s,box[1]-5*s,box[2]+5*s,box[3]+5*s],fill=(31,22,18,255)); d.ellipse(box,fill=(92,26,28,255))
        mk=Image.new('L',(W,H),0); ImageDraw.Draw(mk).ellipse(box,fill=255)
        t=Image.new('RGBA',(W,H),(0,0,0,0)); td=ImageDraw.Draw(t); td.rectangle([box[0],box[1],box[2],box[1]+hh*.36],fill=(250,246,236,255))
        if k==2: td.ellipse([X-a*.6,Y+hh*.35,X+a*.6,Y+hh*1.3],fill=(196,92,88,255))
        m.paste(t,(0,0),Image.composite(t.getchannel('A'),Image.new('L',(W,H),0),mk))
        m=m.rotate(r,resample=Image.BICUBIC).resize((W//s,H//s),Image.LANCZOS)
        o=base.copy(); o.alpha_composite(m,(cx-m.width//2,cy-m.height//2)); o.save(T+f'{n}_{k}.png')
s=Image.new('RGB',(2100,1000),(150,180,150)); x=0
for i,n in enumerate(M):
    for k in(1,2):
        j=Image.open(T+f'{n}_{k}.png'); j.thumbnail((410,480)); s.paste(j,(i*415,(k-1)*490),j)
s.save('/tmp/b2.png')
