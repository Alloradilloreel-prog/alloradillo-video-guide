"""Personaggi disegnati per «Il ladro del museo» (29/12/2026). Origine = piedi, y in su negativa. Riusabile: pers(c, P, t, ...)."""
import cairocffi as C, math
from base import rr,rgb,cl,lerp,ease,out,back,wid,font,txt,wrap
INK='#1d1a2b'
PI=math.pi
def col(c,h,a=1.): c.set_source_rgba(*(rgb(h) if isinstance(h,str) else h),a)
def st(c,w=8,k=None): col(c,k or INK); c.set_line_width(w); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke()
def fs(c,k,w=8,ik=None):
    if k: col(c,k); c.fill_preserve()
    if w: st(c,w,ik)
    else: c.new_path()
def ell(c,x,y,a,b,r=0): c.new_sub_path(); c.save(); c.translate(x,y); c.rotate(r); c.scale(a,b); c.arc(0,0,1,0,2*PI); c.restore(); c.close_path()
def poly(c,P,chiudi=1):
    c.move_to(*P[0])
    for p in P[1:]:
        if len(p)==2: c.line_to(*p)
        else: c.curve_to(*p)
    if chiudi: c.close_path()
def mix(a,b,t): a,b=rgb(a),rgb(b); return tuple(lerp(a[i],b[i],t) for i in range(3))
def scuro(k,q=.25): return mix(k,'#1a1030',q) if isinstance(k,str) else k
def ombra(c,dx=26,a=.16):
    """ombreggia il lato destro della forma corrente (path conservato)"""
    c.save(); p=c.copy_path(); x0,y0,x1,y1=c.path_extents(); c.clip(); c.set_fill_rule(C.FILL_RULE_EVEN_ODD)
    c.rectangle(x0-99,y0-99,x1-x0+198,y1-y0+198); c.save(); c.translate(-dx,-dx*.35); c.append_path(p); c.restore(); col(c,'#170c33',a); c.fill(); c.restore(); c.new_path(); c.append_path(p)
def forma(c,k,w=8,dx=22,a=.16): col(c,k); c.fill_preserve(); ombra(c,dx,a) if dx else None; st(c,w)
# ---------------------------------------------------------------- testa
def capelli_dietro(c,P,w,h):
    s=P.get('cap','corti'); k=P.get('capk','#4a2f22')
    if s=='lunghi': poly(c,[(-w-16,-20),(-w-30,-h-60,w+30,-h-60,w+16,-20),(w+34,60,w+30,110,w+6,132),(-w-6,132),(-w-30,110,-w-34,60,-w-16,-20)]); forma(c,k)
    if s=='caschetto': poly(c,[(-w-14,-10),(-w-24,-h-56,w+24,-h-56,w+14,-10),(w+30,40,w+24,66,w+8,74),(-w-8,74),(-w-24,66,-w-30,40,-w-14,-10)]); forma(c,k)
    if s=='afro': ell(c,0,-34,w+48,h+34); forma(c,k)
    if s=='chignon': ell(c,0,-h-34,40,36); forma(c,k,8,12)
    if s=='code':
        for q in(-1,1): ell(c,q*(w+30),18,30,54,q*-.25); forma(c,k,8,10); ell(c,q*(w+14),-26,11,11); fs(c,P.get('fiocco','#e2464f'),6)
def capelli(c,P,w,h):
    s=P.get('cap','corti'); k=P.get('capk','#4a2f22')
    if s=='corti': poly(c,[(-w-4,-14),(-w-14,-h-30,-34,-h-40,6,-h-26),(w-10,-h-34,w+18,-h+4,w+4,-14),(w-6,-44,w-24,-58,w-40,-60),(0,-50,-w+44,-54,-w+26,-66),(-w+8,-50,-w+4,-30,-w-4,-14)]); fs(c,k,8)
    if s=='riga': poly(c,[(-w-4,-10),(-w-18,-h-40,40,-h-54,w+4,-h+26),(w+12,-h+50,w+8,-30,w+4,-10),(w-4,-46,w-14,-60,w-24,-70),(20,-52,-20,-66,-34,-86),(-44,-60,-w+10,-46,-w-4,-10)]); fs(c,k,8)
    if s in('lunghi','caschetto'): poly(c,[(-w-2,10),(-w-14,-h-34,w+14,-h-34,w+2,10),(w-6,-40,30,-62,10,-76),(-16,-52,-w+14,-40,-w-2,10)]); fs(c,k,8)
    if s=='frangia': poly(c,[(-w-6,34),(-w-20,-h-44,w+20,-h-44,w+6,34),(w-4,10,w-6,-20,w-8,-38),(-w+8,-38),(-w+6,-20,-w+4,10,-w-6,34)]); fs(c,k,8)
    if s=='afro': poly(c,[(-w-2,0),(-w-8,-h-6,w+8,-h-6,w+2,0),(w-10,-46,30,-60,0,-58),(-30,-60,-w+10,-46,-w-2,0)]); fs(c,k,0)
    if s in('chignon','code'): poly(c,[(-w-3,0),(-w-14,-h-32,w+14,-h-32,w+3,0),(w-6,-52,30,-72,0,-70),(-30,-72,-w+6,-52,-w-3,0)]); fs(c,k,8)
    if s=='calvo':
        for q in(-1,1): poly(c,[(q*(w-2),-44),(q*(w+26),-46,q*(w+26),14,q*(w+1),18)]); fs(c,k,7)
    if s=='ciuffo':
        poly(c,[(-w-2,-20),(-w-12,-h-6,-40,-h-26,-20,-h-22),(-10,-h-74,70,-h-66,w+4,-h-10),(w+14,-h+20,w+4,-40,w+2,-20),(w-8,-50,20,-62,-30,-56),(-w+10,-50,-w+4,-34,-w-2,-20)]); fs(c,k,8)
    if s=='ricci':
        A=[(-w,-28,26),(-w+6,-66,30),(-w+38,-h-2,32),(0,-h-14,34),(w-38,-h-2,32),(w-6,-66,30),(w,-28,26)]
        for x,y,r in A: ell(c,x,y,r+4,r+4); fs(c,INK,0)
        for x,y,r in A: ell(c,x,y,r-3,r-3); fs(c,k,0)
def cappello(c,P,w,h):
    s=P.get('cappello'); k=P.get('ck','#2f6f4f'); f=P.get('cf','#f4c542'); y=-h+34
    if not s: return
    if s=='bombetta':
        poly(c,[(-w+4,y),(-w-2,y-118,w+2,y-118,w-4,y)]); forma(c,k); c.rectangle(-w+3,y-26,2*w-6,24); fs(c,f,6); poly(c,[(-w-52,y-14),(-w-20,y+20,w+20,y+20,w+52,y-14),(w+30,y+2,-w-30,y+2,-w-52,y-14)]); forma(c,k,8,0)
    if s=='basco': c.save(); c.translate(10,y-18); c.rotate(.12); ell(c,0,0,w+28,42); c.restore(); forma(c,k); c.move_to(16,y-58); c.line_to(22,y-80); st(c,10)
    if s=='kepi': poly(c,[(-w+2,y+2),(-w-6,y-70),(w+6,y-70),(w-2,y+2)]); forma(c,k); ell(c,0,y-72,w+10,20); forma(c,k); c.rectangle(-w+2,y-20,2*w-4,20); fs(c,scuro(k,.4),6); poly(c,[(-w+10,y),(-w+20,y+30,w-20,y+30,w-10,y)]); fs(c,INK,6); ell(c,0,y-40,15,17); fs(c,f,5)
    if s=='paglia': poly(c,[(-w+10,y-6),(-w+10,y-90,w-10,y-90,w-10,y-6)]); forma(c,k); c.rectangle(-w+10,y-30,2*w-20,22); fs(c,f,6); ell(c,0,y-2,w+66,22); forma(c,k)
    if s=='coppola': poly(c,[(-w-6,y+2),(-w-30,y-66,w-10,y-84,w+8,y-6),(w+44,y+4,w+40,y+22,w+10,y+18),(0,y+6),(-w-6,y+2)]); forma(c,k)
    if s=='tricorno': poly(c,[(-w-54,y+4),(-w-20,y-60,-60,y-96,0,y-100),(60,y-96,w+20,y-60,w+54,y+4),(w,y-22,40,y-34,0,y-36),(-40,y-34,-w,y-22,-w-54,y+4)]); forma(c,k); c.move_to(-w-40,y-6); c.curve_to(-w,y-40,-40,y-52,0,y-54); c.curve_to(40,y-52,w,y-40,w+40,y-6); st(c,8,f); ell(c,w*.5,y-52,13,13); fs(c,'#c8322e',5)
    if s=='cloche': poly(c,[(-w-14,y+36),(-w-10,y-112,w+10,y-112,w+14,y+36),(w-20,y+14,-w+20,y+14,-w-14,y+36)]); forma(c,k); poly(c,[(-w-10,y+8),(-w+30,y-10,w-30,y-10,w+10,y+8),(w+10,y-16),(w-30,y-34,-w+30,y-34,-w-10,y-16)]); fs(c,f,6); ell(c,w-26,y-16,20,20); fs(c,'#ffffff',6)
    if s=='cuoco':
        for x,r in((-44,40),(0,50),(44,40)): ell(c,x,y-86,r,r); fs(c,k,8)
        c.rectangle(-w+16,y-80,2*w-32,82); fs(c,k,0); poly(c,[(-w+14,y-66),(-w+14,y),(w-14,y),(w-14,y-66)],0); st(c,8)
    if s=='postino': poly(c,[(-w-4,y+4),(-w-26,y-62,w+26,y-62,w+4,y+4)]); forma(c,k); poly(c,[(-w+4,y+2),(-w+20,y+34,w-20,y+34,w-4,y+2)]); fs(c,INK,6); ell(c,0,y-26,17,17); fs(c,f,5)
    if s=='fascia': poly(c,[(-w-2,-44),(-w+30,-78,w-30,-78,w+2,-44),(w+2,-66),(w-30,-100,-w+30,-100,-w-2,-66)]); fs(c,k,7)
def testa(c,P,t,occ='n',gx=0,gy=0,b=0,umore=0,ck=.0,bl=None):
    """origine = centro del viso. b=0..1 bocca aperta; umore -1 triste, 0 neutro, 1 sorriso, 2 arrabbiato"""
    w,h=P.get('viso',(84,98)); sk=P.get('pelle','#f1c29a')
    capelli_dietro(c,P,w,h)
    if P.get('cap')!='toga':
        for q in(-1,1): ell(c,q*(w+4),8,20,25); fs(c,sk,7)
        if P.get('orecchini'):
            for q in(-1,1): ell(c,q*(w+8),40,10,12); fs(c,P['orecchini'],5)
    m=P.get('mento',.8)
    poly(c,[(-w,-20),(-w,-h-16,w,-h-16,w,-20),(w,h*.62,w*m*.72,h,0,h),(-w*m*.72,h,-w,h*.62,-w,-20)]); forma(c,sk,8,20,.13)
    if P.get('guance',1):
        for q in(-1,1): ell(c,q*w*.62,34,18,13); col(c,'#e8646a',.28); c.fill()
    bc=P.get('capk','#4a2f22'); bk=P.get('barbak',bc)
    if P.get('barba')=='piena':
        poly(c,[(-w-2,-4),(-w-6,h*.9,-w*.6,h+46,0,h+48),(w*.6,h+46,w+6,h*.9,w+2,-4),(w-16,30,40,34,0,34),(-40,34,-w+16,30,-w-2,-4)]); fs(c,bk,8)
    if P.get('barba')=='pizzo': poly(c,[(-22,78),(-20,h+44,20,h+44,22,78)]); fs(c,bk,6)
    ey=-14; dx=w*.43
    if bl is None: bl=((t+P.get('fase',0))%3.3)<.11
    for q in(-1,1):
        x=q*dx
        if occ=='f' or (bl and occ!='c'):
            c.arc(x,ey-4,17,PI*.12,PI*.88); st(c,7); continue
        r=26 if occ=='g' else 21
        ell(c,x,ey,r,r*1.08); fs(c,P.get('sclera','#ffffff'),6); ell(c,x+gx*9,ey+gy*9,10,11); fs(c,P.get('iride',INK),0)
        ell(c,x+gx*9+3,ey+gy*9-4,3.4,3.4); col(c,'#ffffff'); c.fill() if not P.get('sclera') else c.new_path()
        if occ=='s': c.save(); ell(c,x,ey,r,r*1.08); c.clip(); c.rectangle(x-40,ey-40,80,36); col(c,sk); c.fill(); c.restore(); c.move_to(x-r,ey-3); c.line_to(x+r,ey-3); st(c,6)
        if P.get('ciglia'):
            c.move_to(x+q*(r-2),ey-12); c.line_to(x+q*(r+12),ey-22); st(c,6)
    sy=ey-42-(8 if occ=='g' else 0)
    for q in(-1,1):
        i,o={-1:(-12,6),0:(0,0),1:(2,-2),2:(12,-8)}[umore]
        c.move_to(q*(dx-20),sy+i); c.curve_to(q*(dx-6),sy-6+i*.4,q*(dx+8),sy-6+o*.6,q*(dx+22),sy+o+3); st(c,P.get('soprac',9),P.get('sopk',scuro(bc,.3)))
    n=P.get('naso','a')
    if n=='a': c.move_to(2,-2); c.curve_to(22,20,16,34,-8,32); st(c,7)
    if n=='g': ell(c,2,20,20,17); fs(c,mix(sk,'#e8646a',.25),7)
    if n=='l': c.move_to(4,-16); c.curve_to(34,24,30,40,-6,36); st(c,7)
    if n=='p': c.arc(0,20,11,.2,PI-.2); st(c,7)
    if P.get('baffi'):
        k=P.get('bafk',bc); B=P['baffi']
        if B=='su': poly(c,[(0,42),(-26,30,-60,56,-84,18),(-80,70,-34,78,0,56),(34,78,80,70,84,18),(60,56,26,30,0,42)]); fs(c,k,6)
        if B=='folti': poly(c,[(0,34),(-30,28,-62,48,-66,74),(-40,64,-20,70,0,64),(20,70,40,64,66,74),(62,48,30,28,0,34)]); fs(c,k,6)
        if B=='fini':
            for q in(-1,1): c.move_to(q*5,46); c.curve_to(q*20,42,q*34,46,q*44,38); st(c,7,k)
    my=62 if not P.get('baffi') else 74
    if b>.08: ell(c,0,my+4,20+6*b,5+20*b); fs(c,'#7a1f2b',6); ell(c,0,my+8+14*b,12,4+5*b); col(c,'#e8788a'); c.fill() if b>.4 else c.new_path()
    elif umore==1: c.arc(0,my-22,32,.45,PI-.45); st(c,7)
    elif umore==-1: c.arc(0,my+28,28,PI+.5,2*PI-.5); st(c,7)
    elif umore==2: c.move_to(-22,my+6); c.line_to(22,my+2); st(c,8)
    else: c.move_to(-18,my+2); c.line_to(20,my); st(c,7)
    capelli(c,P,w,h)
    o=P.get('occhiali')
    if o:
        k=P.get('ok',INK)
        for q in(-1,1): ell(c,q*dx,ey,33,32); st(c,7,k)
        c.move_to(-dx+33,ey-2); c.curve_to(-6,ey-10,6,ey-10,dx-33,ey-2); st(c,7,k)
        if o=='stanghe':
            for q in(-1,1): c.move_to(q*(dx+33),ey-4); c.line_to(q*(w+2),ey-10); st(c,6,k)
    cappello(c,P,w,h)
# ---------------------------------------------------------------- corpo
def macchie(c,x,y,an):
    """mano pulita con vernice d'oro sul palmo e sulle dita"""
    for a in(-.62,-.2,.2): c.move_to(x+math.cos(an+a)*18,y+math.sin(an+a)*18); c.line_to(x+math.cos(an+a)*38,y+math.sin(an+a)*38); st(c,10,'#f7b500')
    for dx,dy,r in((-2,2,14),(9,-7,9),(-10,-8,8),(4,12,8)): ell(c,x+dx,y+dy,r,r); col(c,'#f7b500'); c.fill()
    c.move_to(x+6,y+16); c.line_to(x+7,y+36); st(c,9,'#f7b500'); ell(c,x-5,y-5,4,3); col(c,'#fff0b0'); c.fill()
def braccio(c,x0,y0,x1,y1,k,pelle,sp=36,q=1,piega=46,mano=True,guanto=None,ditini=False):
    mac=guanto=='macchie'; guanto=None if mac else guanto
    mx,my=(x0+x1)/2,(y0+y1)/2; dx,dy=x1-x0,y1-y0; L=math.hypot(dx,dy) or 1; nx,ny=-dy/L,dx/L
    if nx*q<0: nx,ny=-nx,-ny
    p=max(0,piega*(1-max(0,L-150)/170)); cx,cy=mx+nx*p*1.5,my+ny*p*1.5
    if mano:
        if ditini:
            for a in(-.62,-.2,.2,.62):
                an=math.atan2(y1-cy,x1-cx)+a; c.move_to(x1,y1); c.line_to(x1+math.cos(an)*38,y1+math.sin(an)*38); st(c,22)
            for a in(-.62,-.2,.2,.62):
                an=math.atan2(y1-cy,x1-cx)+a; c.move_to(x1,y1); c.line_to(x1+math.cos(an)*38,y1+math.sin(an)*38); st(c,11,guanto or pelle)
        ell(c,x1,y1,23,23); fs(c,guanto or pelle,7)
    f=.93; ex,ey=x0+(x1-x0)*f,y0+(y1-y0)*f
    c.move_to(x0,y0); c.curve_to(cx,cy,cx,cy,ex,ey); c.set_line_cap(C.LINE_CAP_BUTT); col(c,INK); c.set_line_width(sp+14); c.set_line_cap(C.LINE_CAP_ROUND); c.stroke()
    c.move_to(x0,y0); c.curve_to(cx,cy,cx,cy,ex,ey); st(c,sp,k)
    if mano and ditini: ell(c,x1,y1,19,19); fs(c,guanto or pelle,0)
    elif mano: ell(c,x1,y1,23,23); fs(c,guanto or pelle,7)
    if mac: macchie(c,x1,y1,math.atan2(y1-cy,x1-cx))
def pers(c,P,t,mani=None,siede=0,dietro=0,ditini=False,tien=None,**k):
    """mani=((x,y),(x,y)) sinistra/destra a schermo, coordinate del corpo; None = lungo i fianchi; 'dietro' = dietro la schiena"""
    sk=P.get('pelle','#f1c29a'); W=P.get('w',88); g=P.get('gambe',170); T=P.get('busto',235); v=P.get('vest','maglia'); vk=P.get('vk','#e8573f'); v2=P.get('v2','#ffffff'); pk=P.get('pk','#34507a')
    if siede: g=120
    yb=-g; ys=yb-T; br=1.6*math.sin(t*2.1+P.get('fase',0))
    # gambe
    gonna=P.get('gonna')
    for q in(-1,1):
        x=q*W*.44; c.move_to(x,yb-20); c.line_to(x,-24); st(c,54 if not gonna else 40); c.move_to(x,yb-20); c.line_to(x,-24); st(c,40 if not gonna else 26,pk if not gonna else P.get('calze',sk))
        poly(c,[(x-24-(10 if q<0 else 0),0),(x-30-(10 if q<0 else 0),-40,x+30+(10 if q>0 else 0),-40,x+24+(10 if q>0 else 0),0)]); fs(c,P.get('scarpe','#3a2430'),7)
    # collo
    rr(c,-26,ys-40,52,70,16); fs(c,scuro(sk,.12),7)
    HY=ys-40-P.get('viso',(84,98))[1]*.72+br
    if v in('cappotto','toga'): fondo=-54 if v=='cappotto' else -70
    elif gonna: fondo=-74 if gonna==1 else yb+44
    else: fondo=yb+8
    lar=W+(34 if gonna else 14 if v=='cappotto' else 18 if v=='toga' else 0)
    # braccia dietro la schiena: solo i gomiti
    maniche=P.get('maniche',vk)
    if mani=='dietro':
        for q in(-1,1): poly(c,[(q*(W-14),ys+34),(q*(W+62),ys+70,q*(W+58),ys+150,q*(W-10),ys+176)]); fs(c,maniche,8)
    if isinstance(mani,tuple):
        for q,m in zip((-1,1),mani):
            if m=='b': poly(c,[(q*(W-14),ys+34),(q*(W+62),ys+70,q*(W+58),ys+150,q*(W-10),ys+176)]); fs(c,maniche,8)
    poly(c,[(-lar,fondo),(-W-6,yb-60,-W-14,ys+60,-W+4,ys+34),(-W+18,ys+8,-46,ys+4,-30,ys),(30,ys),(46,ys+4,W-18,ys+8,W-4,ys+34),(W+14,ys+60,W+6,yb-60,lar,fondo),(lar*.5,fondo+12,-lar*.5,fondo+12,-lar,fondo)]); forma(c,vk,9,26)
    if v=='giacca' or v=='cappotto':
        poly(c,[(-30,ys),(0,ys+118),(30,ys)]); fs(c,v2,7)
        if P.get('cravatta'): poly(c,[(-11,ys+12),(11,ys+12),(15,ys+86),(0,ys+106),(-15,ys+86)]); fs(c,P['cravatta'],5)
        if P.get('papillon'): poly(c,[(0,ys+20),(-34,ys+2),(-34,ys+40),(0,ys+20),(34,ys+2),(34,ys+40)]); fs(c,P['papillon'],6)
        for q in(-1,1): poly(c,[(q*30,ys),(q*52,ys+30),(q*34,ys+52),(0,ys+120)],0); st(c,7)
        c.move_to(0,ys+120); c.line_to(0,fondo+6); st(c,6)
        for y in range(2): ell(c,14,ys+150+y*44,6,6); fs(c,P.get('bott','#f4c542'),3)
    if v=='divisa':
        c.move_to(0,ys+14); c.line_to(0,fondo+6); st(c,6)
        for y in range(4): ell(c,0,ys+44+y*46,8,8); fs(c,'#f4c542',4)
        for q in(-1,1): poly(c,[(q*W*.36,ys+66),(q*W*.86,ys+66),(q*W*.86,ys+112),(q*W*.61,ys+124),(q*W*.36,ys+112)]); st(c,6); c.move_to(q*(W-26),ys+18); c.line_to(q*(W-2),ys+30); st(c,14,'#f4c542')
        c.rectangle(-W+2,yb-26,2*W-4,24); fs(c,INK,4); c.rectangle(-16,yb-28,32,28); fs(c,'#f4c542',5)
    if v=='camicia':
        poly(c,[(-30,ys),(0,ys+36),(30,ys),(40,ys+26),(12,ys+58),(0,ys+36),(-12,ys+58),(-40,ys+26)]); fs(c,v2,6); c.move_to(0,ys+40); c.line_to(0,fondo+6); st(c,5)
        for y in range(3): ell(c,0,ys+80+y*44,5,5); fs(c,INK,0)
    if v=='maglia': c.arc(0,ys-4,40,.12,PI-.12); st(c,12); c.arc(0,ys-4,40,.12,PI-.12); st(c,5,v2)
    if v=='righe':
        c.save(); poly(c,[(-lar,fondo),(-W-6,yb-60,-W-14,ys+60,-W+4,ys+34),(-W+18,ys+8,-46,ys+4,-30,ys),(30,ys),(46,ys+4,W-18,ys+8,W-4,ys+34),(W+14,ys+60,W+6,yb-60,lar,fondo)]); c.clip()
        y=ys+40
        while y<fondo: c.rectangle(-W-40,y,2*W+80,17); col(c,v2); c.fill(); y+=42
        c.restore()
    if v=='abito':
        c.move_to(-W+2,yb-52); c.curve_to(-20,yb-40,20,yb-40,W-2,yb-52); st(c,18); c.move_to(-W+2,yb-52); c.curve_to(-20,yb-40,20,yb-40,W-2,yb-52); st(c,8,v2); poly(c,[(-34,ys),(-20,ys+44,20,ys+44,34,ys)]); fs(c,sk,6)
    if v=='toga':
        for q in(0,1,2): c.move_to(-W+16+q*34,ys+22+q*8); c.curve_to(-20+q*36,ys+120,10+q*34,yb-40,-40+q*50,fondo-4); st(c,6)
        c.move_to(-W+10,ys+26); c.curve_to(-10,ys+90,60,ys+140,W+4,ys+190); st(c,9)
    if P.get('grembiule'):
        poly(c,[(-W*.62,ys+66),(W*.62,ys+66),(W*.86,fondo-14),(-W*.86,fondo-14)]); fs(c,P['grembiule'],7)
        for q in(-1,1): c.move_to(q*W*.6,ys+66); c.line_to(q*26,ys+4); st(c,7)
    if P.get('collana'):
        for a in range(9): an=.25+(PI-.5)*a/8; ell(c,math.cos(an)*46,ys+4+math.sin(an)*44,9,9); fs(c,P['collana'],4)
    if P.get('sciarpa'):
        rr(c,-52,ys-22,104,44,20); fs(c,P['sciarpa'],7); poly(c,[(14,ys+10),(48,ys+10),(54,ys+110),(18,ys+112)]); fs(c,P['sciarpa'],7)
    if tien: tien(c,'sotto')
    c.save(); c.translate(P.get('hx',0),HY); testa(c,P,t,**k); c.restore()
    if mani!='dietro':
        if mani is None: mani=((-W-34,yb+6),(W+34,yb+6))
        for q,m in zip((-1,1),mani):
            if m and m!='b': braccio(c,q*(W-16),ys+44,m[0],m[1],maniche,sk,36,q,guanto=(P.get('guanti') or (None,None))[0 if q<0 else 1],ditini=ditini)
    if tien: tien(c,'sopra')
def altezza(P): return P.get('gambe',170)+P.get('busto',235)+40+P.get('viso',(84,98))[1]*1.72
