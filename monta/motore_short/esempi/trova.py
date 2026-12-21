from com import *
# formato «lampo»: 8 secondi, ciclo perfetto, soluzione solo in un battito prima della fine
DUR=8.0; R0=5; C0=3
def draw(c,t,W,H):
    sfondo(c,W,H,'#ffd45c',t*0,a=.18)
    titolo(c,["CE N'È UNA","DIVERSA"],320,130,1+.03*math.sin(t*2*math.pi/2),['#ffffff','#ffe27a'])
    f=t-6.6; 
    for r in range(8):
        for k in range(6):
            x,y=165+k*142,560+r*118; w=(r==R0 and k==C0); p=1
            if f>0 and w: p=1+.55*math.sin(min(1,f/1.2)*math.pi)
            c.save(); c.translate(x,y); c.scale(p,p)
            if w and f>0 and f<1.25: c.arc(0,-8,62,0,7); col(c,'#d8303a'); c.fill()
            col(c,'#ffffff' if w and 0<f<1.25 else INK); c.new_sub_path(); c.arc(0,-8,33,0,7); c.set_line_width(15); c.stroke()
            if w: c.move_to(10,4); c.line_to(32,28); c.set_line_width(13); c.set_line_cap(C.LINE_CAP_BUTT); c.stroke()
            c.restore()
    # barra del tempo
    q=min(1,t/6.6); rr(c,140,1500,800,30,15); col(c,'#ffffff',.7); c.fill()
    if q<.985: rr(c,140,1500,max(30,800*(1-q)),30,15); col(c,'#e8573f'); c.fill()
    firma(c,W,60,130)
eff=[(j*1.1,'tick') for j in range(6)]+[(6.6,'ding')]
fai('trova',draw,DUR,eff,'Jane Street.mp3',40,[0,3,7,7.9])
