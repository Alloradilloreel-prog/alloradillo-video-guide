"""Befana in stile film d'animazione: linea scura, tinte piatte, una sola ombra."""
import cairosvg,os,random
os.makedirs('t',exist_ok=True); random.seed(3)
L='#1f1612'
def P(d,f,w=7,extra=''): return f'<path d="{d}" fill="{f}" stroke="{L}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def S(d,f,o=.3): return f'<path d="{d}" fill="{f}" opacity="{o}"/>'
def N(d,w=5,c=L): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def fiore(x,y,r,c='#e9c46a'):
    import math
    return ''.join(f'<circle cx="{x+r*math.cos(a*1.2566):.1f}" cy="{y+r*math.sin(a*1.2566):.1f}" r="{r*.62:.1f}" fill="{c}"/>' for a in range(5))+f'<circle cx="{x}" cy="{y}" r="{r*.5:.1f}" fill="#7a1f22"/>'
def salva(nome,w,h,corpo,sc=1.0):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{corpo}</svg>'
    open(f't/{nome}.svg','w').write(s); cairosvg.svg2png(bytestring=s.encode(),write_to=f't/{nome}.png',scale=sc)
ROSSO='#9c2a2c';ROSSOS='#6f1a20';PEL='#e9b48c';PELS='#c98762'
def testa(bocca='chiusa',occhi='furbi'):
    # viso 400x420, centro 200,220
    b=''
    # fazzoletto dietro
    b+=P('M58 250 C30 120 90 22 205 20 C322 22 376 122 346 252 C340 330 292 392 204 398 C118 392 66 330 58 250 Z',ROSSO)
    # viso
    b+=P('M96 236 C92 140 138 96 206 96 C274 96 316 142 308 238 C302 318 262 366 204 370 C144 366 102 316 96 236 Z',PEL,6)
    b+=S('M96 236 C92 180 108 140 140 116 C120 190 124 290 176 362 C130 350 100 304 96 236 Z',PELS,.45)
    # capelli bianchi
    b+=P('M112 176 C118 126 156 100 206 98 C190 126 160 150 112 176 Z','#eee8dc',5)+P('M298 176 C290 126 254 100 206 98 C220 126 250 152 298 176 Z','#eee8dc',5)
    b+=N('M132 150 C150 132 170 118 188 108',3,'#b9b0a2')+N('M280 150 C262 132 244 118 226 108',3,'#b9b0a2')
    # guance
    b+='<ellipse cx="136" cy="272" rx="24" ry="17" fill="#d9705a" opacity=".5"/><ellipse cx="276" cy="272" rx="24" ry="17" fill="#d9705a" opacity=".5"/>'
    # occhi
    for x,s in((156,1),(254,-1)):
        ry=22 if occhi=='sorpresa' else 15
        b+=f'<ellipse cx="{x}" cy="214" rx="23" ry="{ry}" fill="#fbf7ee" stroke="{L}" stroke-width="5"/><circle cx="{x+4*s if occhi=="furbi" else x}" cy="216" r="9" fill="#2a1c14"/><circle cx="{x+7*s-3}" cy="212" r="3" fill="#fff"/>'
        if occhi=='furbi': b+=P(f'M{x-25} 206 Q{x} 188 {x+25} 206 Q{x} 200 {x-25} 206 Z',PEL,4)
        b+=N(f'M{x-22} 240 Q{x} 250 {x+20} 240',3,PELS)
    y=172 if occhi!='sorpresa' else 158
    b+=N(f'M130 {y+8} Q152 {y-12} 184 {y+10}',9,'#d8d0c2')+N(f'M280 {y+8} Q258 {y-12} 226 {y+10}',9,'#d8d0c2')
    b+=N(f'M130 {y+3} Q152 {y-18} 184 {y+4}',3)+N(f'M280 {y+3} Q258 {y-18} 226 {y+4}',3)
    # bocca
    if bocca=='chiusa': b+=N('M160 322 Q206 342 250 316',6)+N('M150 314 Q156 322 164 324',4)
    elif bocca=='media': b+=P('M168 314 Q206 330 244 310 Q238 344 206 346 Q176 344 168 314 Z','#5a1c1c',5)
    else: b+=P('M160 308 Q206 326 252 304 Q250 360 206 362 Q166 360 160 308 Z','#5a1c1c',5)+P('M186 318 L204 322 L202 336 L188 333 Z','#fbf7ee',3)
    # naso adunco
    b+=P('M190 196 C186 236 160 264 166 286 C172 306 206 312 226 296 C246 280 232 250 222 196',PEL,6)+S('M190 200 C186 236 160 264 166 286 C172 304 196 310 214 304 C190 292 186 250 200 200 Z',PELS,.5)
    b+='<circle cx="224" cy="262" r="8" fill="#a8623f" stroke="#1f1612" stroke-width="3"/>'
    b+=N('M120 262 Q132 290 128 312',3,PELS)+N('M290 262 Q278 290 284 312',3,PELS)
    # bordo del fazzoletto + nodo
    b+=P('M58 250 C30 120 90 22 205 20 C322 22 376 122 346 252 C344 286 334 316 316 340 C318 240 322 150 270 116 C236 92 176 92 142 116 C90 152 92 240 92 336 C72 312 62 284 58 250 Z',ROSSO,7)
    b+=S('M58 250 C30 120 90 22 205 20 C120 50 70 140 92 336 C72 312 62 284 58 250 Z',ROSSOS,.6)
    for x,y,r in((92,120,9),(150,58,10),(232,50,9),(300,92,10),(334,170,9),(72,200,8),(330,250,8),(80,280,7)): b+=fiore(x,y,r)
    b+=P('M172 382 C140 392 112 420 104 452 C140 446 176 430 198 398 Z',ROSSO,6)+P('M236 382 C268 392 298 420 304 452 C268 446 232 430 210 398 Z',ROSSO,6)+P('M176 374 C190 362 220 362 232 374 C240 392 226 408 204 408 C182 408 168 392 176 374 Z',ROSSO,6)
    return b
def scopa(x,y0,y1):
    b=P(f'M{x-9} {y0} L{x+9} {y0} L{x+8} {y1-240} L{x-8} {y1-240} Z','#8a5a30',6)
    b+=P(f'M{x-26} {y1-250} L{x+26} {y1-250} C{x+44} {y1-170} {x+84} {y1-80} {x+92} {y1} C{x+40} {y1+14} {x-40} {y1+14} {x-92} {y1} C{x-84} {y1-80} {x-44} {y1-170} {x-26} {y1-250} Z','#d3a04c',7)
    for k in range(-6,7): b+=N(f'M{x+k*3.4} {y1-215} Q{x+k*7} {y1-110} {x+k*13} {y1-6-abs(k)}',3,'#8f6426')
    b+=P(f'M{x-32} {y1-246} L{x+32} {y1-246} L{x+38} {y1-214} L{x-38} {y1-214} Z',ROSSO,5)
    return b
def corpo():
    # figura 900x1300 senza piedi: orlo a y=1240
    b=scopa(742,120,1236)
    # sacco sulle spalle
    b+=P('M214 520 C96 520 40 640 58 778 C74 884 180 916 270 880 L330 560 Z','#b08a5b')+S('M58 778 C74 884 180 916 270 880 L290 780 C200 830 110 800 58 700 Z','#5e4022',.35)
    for y in(600,660,720,780,840): b+=N(f'M{84+abs(y-720)*.2} {y} Q170 {y+22} 262 {y+6}',2.5,'#7d5c34')
    # gonna
    b+=P('M318 660 C262 800 196 1040 168 1216 C250 1256 330 1236 400 1250 C480 1262 560 1236 716 1222 C690 1040 640 800 586 660 Z','#5d3f2c',8)
    b+=S('M318 660 C262 800 196 1040 168 1216 C220 1244 280 1236 330 1238 C318 1040 340 820 380 660 Z','#2b1a12',.42)
    for a,c in(('M420 700 Q410 960 396 1240',5),('M500 700 Q520 960 540 1240',5),('M560 720 Q612 960 640 1228',5)): b+=N(a,c,'#3a2519')
    # toppe
    def toppa(x,y,w,h,c,r):
        q=f'<g transform="translate({x} {y}) rotate({r})">'+P(f'M0 0 L{w} 6 L{w-6} {h} L4 {h-4} Z',c,5)
        for i in range(0,w,22): q+=N(f'M{i+4} -8 L{i+6} 10',3)+N(f'M{i+4} {h-10} L{i+6} {h+8}',3)
        return q+'</g>'
    b+=toppa(262,1010,104,96,'#c5722e',-8)+toppa(556,900,92,104,'#3f6f73',9)+toppa(430,1096,96,84,'#a9893a',4)
    # scialle
    b+=P('M448 432 C330 440 250 520 222 650 C214 716 236 760 262 782 C330 760 380 790 448 846 C520 790 576 760 640 782 C672 756 690 716 680 650 C650 520 566 440 448 432 Z','#7b7f86',8)
    b+=S('M448 432 C330 440 250 520 222 650 C214 716 236 760 262 782 C300 768 330 772 356 786 C330 660 370 520 448 432 Z','#3c4048',.42)
    for k in range(9):
        x=270+k*46; y=782+ (70-abs(k-4)*17 if k!=4 else 72); b+=N(f'M{x} {y-14} L{x-6} {y+34}',5,'#5d6168')+N(f'M{x+10} {y-12} L{x+12} {y+32}',5,'#5d6168')
    for d in('M300 560 Q448 640 600 560','M268 640 Q448 740 636 640','M270 712 Q448 810 632 712'): b+=N(d,4,'#575b62')
    # mano sulla scopa
    b+=P('M620 610 C660 588 706 590 740 612 L748 668 C708 676 660 684 628 690 Z','#7b7f86',7)
    b+=P('M716 606 C742 592 776 600 782 622 C788 650 776 676 746 678 C722 678 708 660 710 636 Z',PEL,6)+N('M724 628 L772 624',3.5)+N('M724 644 L774 642',3.5)+N('M728 660 L768 660',3.5)
    # mano che tiene il sacco
    b+=P('M300 640 C330 622 366 630 372 654 C376 680 352 696 326 692 C304 688 290 664 300 640 Z',PEL,6)+N('M318 646 L360 652',3.5)+N('M314 662 L358 668',3.5)
    return b
def tutto():
    for bo in('chiusa','media','aperta'):
        for oc in('furbi','sorpresa'): salva(f'bef_testa_{bo}_{oc}',410,470,testa(bo,oc),1.8)
    salva('bef_corpo',900,1300,corpo(),1.4)
if __name__=='__main__': tutto()
