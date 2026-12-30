# tre copertine 16:9 (prove per il giudice)
from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter
LORA='/mnt/skills/examples/canvas-design/canvas-fonts/Lora-Bold.ttf'
def tre():  # le tre che gridano «Io!»: nessuna spicca come risposta
    a,b,c=[Image.open(f'/tmp/bf_O_{t}.jpg').convert('RGB') for t in('20.05','19.40','20.90')];W,H=a.size
    m=Image.new('L',a.size,0);ImageDraw.Draw(m).rectangle((0,0,int(W*.339),H),fill=255);b.paste(a,(0,0),m.filter(ImageFilter.GaussianBlur(4)))
    m=Image.new('L',a.size,0);ImageDraw.Draw(m).rectangle((int(W*.657),0,W,H),fill=255);b.paste(c,(0,0),m.filter(ImageFilter.GaussianBlur(4)));b.save('/tmp/tre_io.jpg',quality=97)
tre()
lora=lambda n:ImageFont.truetype(LORA,n)
def fai(src,box,testi,out):
    im=Image.open(src).convert('RGB');W,H=im.size
    im=im.crop([int(box[0]*W),int(box[1]*H),int(box[2]*W),int(box[3]*H)]).resize((1280,720),Image.LANCZOS)
    im=ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.10)).enhance(1.15);d=ImageDraw.Draw(im)
    for t,x,y,n in testi:d.text((x,y),t,font=lora(n),anchor='mm',fill=(255,250,238),stroke_width=10,stroke_fill=(20,24,46))
    im.save('/tmp/cop/'+out,quality=93)
fai('/tmp/bf_O_81.00.jpg',(0,0,1,1),[('Quale fai entrare?',640,80,104)],'A.jpg')
fai('/tmp/tre_io.jpg',(.025,.035,.985,.995),[('Due sono ladri',640,628,136)],'B.jpg')
fai('/tmp/bf_O_68.50.jpg',(.12,.05,.88,.81),[('È lei?',985,560,190)],'C.jpg')
s=Image.new('RGB',(1000,190),'white')
for k,c in enumerate('ABC'):s.paste(Image.open(f'/tmp/cop/{c}.jpg').resize((320,180)),(5+k*330,5))
s.save('/tmp/cop/foglio.jpg')
