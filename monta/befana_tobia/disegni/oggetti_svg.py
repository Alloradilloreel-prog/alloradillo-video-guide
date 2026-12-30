from befana_svg import P,S,N,salva,testa,scopa,fiore,L,ROSSO,ROSSOS,PEL,PELS
def stivale(c,cs,lucido=True,extra=''):
    # stivaletto rivolto a destra, 420x330, suola a y=300
    b=P('M92 20 C92 90 88 150 78 214 C72 262 84 288 120 290 L356 290 C392 290 402 262 384 232 C364 200 306 190 262 172 C232 158 226 90 230 20 Z',c,8)
    b+=S('M92 20 C92 90 88 150 78 214 C72 262 84 288 120 290 L240 290 C150 270 130 200 140 20 Z',cs,.55)
    b+=P('M74 284 L392 284 L392 312 L176 312 L172 304 L150 304 L146 322 L78 322 Z','#2a1d17',7)
    if lucido: b+='<path d="M300 206 C340 214 362 226 368 246" stroke="#fff" stroke-width="13" stroke-linecap="round" fill="none" opacity=".9"/><path d="M206 40 C204 90 208 130 222 158" stroke="#fff" stroke-width="10" stroke-linecap="round" fill="none" opacity=".6"/><circle cx="282" cy="198" r="7" fill="#fff" opacity=".9"/>'
    b+=P('M88 120 L230 120 L236 152 L85 152 Z','#c79a2e' if lucido else cs,6)
    if lucido: b+=P('M140 112 L184 112 L184 160 L140 160 Z','#f0c550',6)+P('M151 124 L173 124 L173 148 L151 148 Z','#c79a2e',4)
    return b+extra
def rotta():
    b=P('M92 20 C92 90 88 150 78 214 C72 262 84 288 120 290 L300 286 L318 254 L352 238 C330 204 296 188 262 172 C232 158 226 90 230 20 Z','#7a5133',8)
    b+=S('M92 20 C92 90 88 150 78 214 C72 262 84 288 120 290 L230 288 C150 270 130 200 140 20 Z','#3e2616',.5)
    # calzino a righe e ditone
    b+=P('M296 200 C330 196 372 214 392 236 C404 262 392 282 366 286 L296 286 Z','#d9d2c2',6)+N('M322 200 L316 284',9,'#b5383a')+N('M350 208 L346 284',9,'#b5383a')
    b+=P('M362 214 C396 202 436 216 444 244 C450 274 424 290 394 286 C372 282 358 258 362 214 Z',PEL,7)+P('M414 220 C432 222 442 236 440 250 C426 250 414 240 414 220 Z','#fbe3d0',4)+S('M362 220 C360 262 374 284 396 286 C380 262 374 240 378 212 Z',PELS,.6)
    # tomaia che si apre
    b+=P('M262 172 C300 182 340 198 358 226 L340 220 L332 236 L316 222 L304 238 L290 214 Z','#8d6140',6)
    # suola staccata
    b+=P('M74 284 L300 284 C340 292 392 306 424 330 L408 342 C362 318 320 312 176 312 L172 304 L150 304 L146 322 L78 322 Z','#2a1d17',7)
    for x in(322,346,370): b+=N(f'M{x} {292+ (x-322)*.22} L{x+3} {280+(x-322)*.22}',4,'#c9b48c')
    # lacci e toppa
    b+=N('M150 70 L226 92 M152 104 L228 78 M150 130 L230 118',6,'#d8c7a2')+N('M226 118 C262 130 276 108 296 124',5,'#d8c7a2')
    b+='<g transform="translate(120 188) rotate(-7)">'+P('M0 0 L72 4 L68 60 L4 56 Z','#c5722e',5)+''.join(N(f'M{i} -7 L{i+2} 8',3)+N(f'M{i} 50 L{i+2} 66',3) for i in(8,28,48,64))+'</g>'
    return b
def coppia(sin,des):
    return f'<g transform="translate(470 0) scale(-1 1)">{sin}</g><g transform="translate(470 0)">{des}</g>'
def cart(t): return N('M250 164 C276 150 300 130 316 96',5,'#8d6a3a')+f'<g transform="translate(300 18) rotate(9)">'+P('M22 0 L176 0 L176 84 L22 84 L0 42 Z','#fff6d8',6)+f'<circle cx="22" cy="42" r="8" fill="{L}"/><text x="104" y="61" font-family="DejaVu Sans" font-weight="bold" font-size="46" text-anchor="middle" fill="#c0272d">{t}</text></g>'
nero=stivale('#25262c','#0c0c10'); salva('piedi_nuovi_a',960,350,coppia(nero,nero),1.6)
verde=stivale('#25262c','#0c0c10',extra=cart('-50%')); salva('piedi_nuovi_b',960,350,coppia(nero,verde),1.6)
salva('piedi_rotti',960,350,coppia(rotta(),rotta()),1.6)
gial=stivale('#c8872b','#7f4a12'); salva('piedi_tobia_nuove',960,350,coppia(gial,gial),1.6)
# scarpa nuova di Tobia per il finale, intera e bucata
salva('scarpa_fin_a',480,350,stivale('#c8872b','#7f4a12'),2.4)
dito=P('M352 214 C392 196 452 206 462 242 C468 276 436 294 396 288 C366 284 346 256 352 214 Z',PEL,8)+P('M430 212 C450 216 460 230 458 246 C442 246 430 234 430 212 Z','#fbe3d0',4)+S('M352 222 C350 264 372 288 400 288 C380 262 372 240 376 208 Z',PELS,.6)+P('M330 196 L356 186 L352 206 L384 200 L368 220 L392 230 L366 240 L386 262 L358 258 L352 284 L334 262 C322 240 322 214 330 196 Z','#8a5517',6)+P('M346 212 C390 194 452 206 462 242 C468 276 436 294 396 288 C364 284 342 256 346 212 Z',PEL,8)+P('M430 212 C450 216 460 230 458 246 C442 246 430 234 430 212 Z','#fbe3d0',4)
salva('scarpa_fin_b',480,350,stivale('#c8872b','#7f4a12',extra=dito),2.4)
# --- Befana di profilo in volo (1500x1000), scopa orizzontale, verso destra
def volo():
    b=''
    # scopa: manico
    b+=P('M330 640 L1420 560 L1422 580 L332 664 Z','#8a5a30',6)
    b+=P('M356 610 C250 580 120 560 30 590 C20 660 30 730 60 770 C160 770 270 720 360 690 Z','#d3a04c',7)
    for k in range(11): b+=N(f'M340 {618+k*6.4} Q190 {600+k*13} {46+k*2} {602+k*15}',3,'#8f6426')
    b+=P('M330 604 L384 600 L390 690 L338 696 Z',ROSSO,5)
    # scialle che svolazza dietro
    b+=P('M690 330 C600 330 470 300 380 340 C430 360 420 390 380 410 C450 420 470 450 440 480 C540 500 640 520 700 540 Z','#7b7f86',7)+N('M660 380 Q540 360 440 366',4,'#575b62')+N('M660 450 Q560 440 490 440',4,'#575b62')
    # gonna
    b+=P('M660 520 C620 580 560 640 540 720 C620 760 800 740 960 720 C1010 700 1030 640 1010 600 C960 560 880 540 840 520 Z','#5d3f2c',8)+S('M660 520 C620 580 560 640 540 720 C600 744 680 744 740 742 C700 680 700 600 740 530 Z','#2b1a12',.4)
    b+='<g transform="translate(770 610) rotate(-6)">'+P('M0 0 L92 6 L86 84 L4 80 Z','#c5722e',5)+''.join(N(f'M{i} -8 L{i+2} 9',3)+N(f'M{i} 72 L{i+2} 90',3) for i in(10,32,54,76))+'</g>'
    # gambe avanti con calze a righe
    for dy,c in((30,'#b9b2a2'),(0,'#d9d2c2')):
        b+=P(f'M960 {612+dy} L1150 {620+dy} L1150 {672+dy} L950 {690+dy} Z',c,6)
        for x in(990,1030,1070,1110): b+=N(f'M{x} {616+dy} L{x-3} {680+dy}',11,'#b5383a')
    # busto
    b+=P('M700 300 C650 380 640 470 660 560 C730 580 830 570 880 540 C900 440 870 350 820 300 Z','#7b7f86',8)+S('M700 300 C650 380 640 470 660 560 C690 570 720 572 740 570 C710 480 716 380 760 300 Z','#3c4048',.42)
    # braccio
    b+=P('M760 390 C820 400 900 470 960 540 L920 590 C850 560 770 510 730 460 Z','#6d7178',7)+P('M926 546 C950 530 984 540 988 566 C988 596 962 610 938 602 C916 594 912 564 926 546 Z',PEL,6)+N('M940 560 L978 566',3.5)+N('M936 578 L974 584',3.5)
    # sacco
    b+=P('M690 330 C600 250 480 270 470 380 C466 480 560 530 670 500 Z','#b08a5b',7)+N('M500 360 Q580 390 670 380',3,'#7d5c34')+N('M500 430 Q580 460 660 440',3,'#7d5c34')
    # testa di profilo
    b+=P('M640 200 C630 90 730 20 830 40 C900 56 930 110 930 160 C930 250 890 330 800 330 C710 330 650 280 640 200 Z',ROSSO,8)
    b+=P('M860 96 C910 110 930 150 926 186 C960 200 1010 222 1030 256 C1000 262 960 262 934 250 C934 262 926 272 922 280 C930 296 916 324 884 326 C850 326 820 290 812 240 C806 180 820 120 860 96 Z',PEL,7)
    b+=P('M860 96 C890 100 912 118 920 140 C890 146 860 150 832 172 C834 140 842 112 860 96 Z','#eee8dc',5)
    b+='<ellipse cx="896" cy="190" rx="14" ry="17" fill="#fbf7ee" stroke="#1f1612" stroke-width="5"/><circle cx="901" cy="191" r="7" fill="#2a1c14"/><ellipse cx="868" cy="246" rx="20" ry="14" fill="#d9705a" opacity=".5"/>'
    b+=N('M876 164 Q896 150 918 164',8,'#d8d0c2')+N('M876 160 Q896 146 918 160',3)+P('M918 282 Q892 296 872 282 Q880 306 904 306 Q920 300 918 282 Z','#5a1c1c',5)
    for x,y,r in((690,110,11),(770,64,10),(700,210,11),(770,270,10),(780,150,11),(850,64,8)): b+=fiore(x,y,r)
    b+=P('M790 322 C750 350 700 356 670 340 C690 316 740 300 780 306 Z',ROSSO,6)
    return b
salva('bef_volo',1500,800,volo(),1.2)
# sciarpa di Blanka e scialle di Ada (di carta, sopra i vestiti estivi)
def sciarpa(c,cs):
    b=P('M30 40 C80 70 180 70 232 38 C250 60 246 92 222 104 C160 126 90 122 42 104 C18 92 14 60 30 40 Z',c,7)+P('M150 104 L206 100 L220 300 L150 304 Z',c,7)
    for y in range(290,312,40): pass
    for x in range(156,220,12): b+=N(f'M{x} 304 L{x+1} 326',4,cs)
    for y in(140,190,240): b+=N(f'M154 {y} L212 {y-3}',10,cs)
    return b+N('M40 78 C90 98 170 98 226 72',5,cs)
salva('sciarpa_b',260,340,sciarpa('#d9a21b','#a87408'),1.6)
# sacco pieno, dolci
def caramella(c): return P('M10 30 L40 48 L40 72 L10 90 Z',c,5)+P('M150 30 L120 48 L120 72 L150 90 Z',c,5)+f'<circle cx="80" cy="60" r="42" fill="{c}" stroke="{L}" stroke-width="6"/>'+N('M58 34 C80 50 80 72 60 90',8,'#fff')+N('M96 28 C112 48 110 76 98 92',8,'#fff')
for k,c in enumerate(('#c0392b','#2f7f79','#e0a526','#8e4a8c')): salva(f'car_{k}',160,120,caramella(c),1.2)
salva('sacco',520,560,P('M200 120 C60 200 20 360 40 470 C70 540 200 548 270 546 C360 546 470 536 486 460 C500 350 450 200 320 120 Z','#b08a5b',8)+S('M200 120 C60 200 20 360 40 470 C70 540 170 546 220 546 C120 460 130 260 230 130 Z','#5e4022',.4)+P('M176 116 L346 116 L356 146 L170 146 Z',ROSSO,6)+P('M190 116 C160 70 170 40 200 30 L236 60 L262 24 L292 62 L330 34 C352 60 352 90 336 116 Z','#c49d6c',7)+N('M100 330 Q200 370 300 350',3,'#7d5c34')+N('M160 430 Q280 460 420 420',3,'#7d5c34'),1.3)
salva('bastoncino',160,360,'<path d="M50 340 L50 110 C50 50 130 50 130 110" fill="none" stroke="#1f1612" stroke-width="46" stroke-linecap="round"/><path d="M50 340 L50 110 C50 50 130 50 130 110" fill="none" stroke="#f6efe2" stroke-width="32" stroke-linecap="round"/><path d="M50 340 L50 110 C50 50 130 50 130 110" fill="none" stroke="#c0272d" stroke-width="32" stroke-dasharray="26 30"/>',1.2)
