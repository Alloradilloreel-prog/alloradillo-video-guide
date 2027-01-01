from s_fontana import *
LB='lib_'
def palla_(x,y,z,s=1.,ap=0):
    g=vuoto(x,y,z,0,s); o=mat('#b98a2e',.28,metal=1,rum=8); sfera(0,0,.55,.55,o,par=g); toro(0,0,.55,.55,.022,mat('#8a6420',.35,metal=1),None,g); cil(0,0,1.06,.07,.12,o,par=g); tornito([(.07,0),(.05,.2),(.01,.62),(0,.63)],0,0,1.16,o,g); cil(0,0,-.03,.3,.06,mat('#3a2418',.5),par=g)
    for a,b in((-18,12),(14,-14),(34,20)):
        a,b=math.radians(a),math.radians(b); v=Vector((math.sin(a)*math.cos(b),-math.cos(a)*math.cos(b),math.sin(b))); c=sfera(0,0,0,.07,mat('#140d06',1),(1,1,.25),g); c.location=Vector((0,0,.55))+v*.546; c.rotation_euler=v.to_track_quat('Z','Y').to_euler(); t=toro(0,0,0,.075,.018,mat('#7a5a20',.4,metal=1),None,g); t.location=Vector((0,0,.55))+v*.548; t.rotation_euler=v.to_track_quat('Z','Y').to_euler()
    return g
def libro(x,y,z,tes='lib_ordine',s=1.,rot=0):
    g=vuoto(x,y,z,rot,s); box(0,0,0,2.9,1.95,.07,mat('#5a2f1c',.5),.03,None,g)
    for q in(-1,1): box(q*.69,0,.07,1.34,1.8,.12,mat('#eadcb8',.9),.03,None,g); o=box(q*.69,0,.192,1.32,1.78,.004,img_mat(f'tx/{tes}_{"s" if q<0 else "d"}.png',r=.9),0,None,g); uvpiano(o,1.32,1.78)
    return g
def uvpiano(o,w,h):
    me=o.data; u=me.uv_layers.new() if not me.uv_layers else me.uv_layers[0]
    for l in me.loops: v=me.vertices[l.vertex_index].co; u.data[l.index].uv=(v.x/w+.5,v.y/h+.5)
def scriv(tes,nome):
    nuovo(); sala('#3a4a58'); tavolo(0,0,4.2,2.6,.9,'#6a3f22'); libro(0,-.15,.9,tes); cil(1.85,.75,.9,.06,.5,'#f4efe2'); sfera(1.85,.75,1.48,.05,mat('#ffcf7a',.5,em=18),(1,1,1.6)); punto(1.85,.6,1.65,40,'#ffb45a',.08); cil(-1.8,.75,.9,.14,.2,mat('#22303a',.2,coat=1),.1); tubo([(-1.8,.75,1.0),(-1.7,.85,1.6)],.02,'#f2efe6')
    area(0,-2.5,4.2,(0,0,1),2,160,'#ffe6c0'); scatti([(nome,(0,-2.1,3.25),(0,-.12,.95),44,8),(nome+'2',(-.95,-1.5,2.0),(.55,-.15,1.05),50,3)])
if __name__=='__main__':
    nuovo(); sala('#4a5a58'); tavolo(0,0,3.6,1.9,.9); palla_(0,0,.96); fontana(-1.05,1.0,rot=28,testa=(4,-8),braccia=((-.3,-.3,.95),(.5,-.45,1.1))); cardinale(1.15,1.05,rot=-28,i=1,bocca='o'); operaio(.15,1.55,0,7,bocca='o')
    scatti([('palla_a',(.3,-4.2,1.9),(0,.2,1.45),42,3),('palla_b',(.1,-2.2,1.75),(0,0,1.5),60,2.6)])
    # quello che tutti immaginavano: l'urna di Cesare
    nuovo(); cielo('#2a2418',.5); box(0,0,-.1,10,10,.1,mat('#3a2a1a',.8),0); o=mat('#c9983a',.25,metal=1); tornito([(0,0),(.3,0),(.34,.06),(.16,.16),(.2,.26),(.5,.55),(.56,.85),(.44,1.1),(.3,1.18),(.36,1.24),(.34,1.28),(0,1.42),(.0,1.43)],0,0,0,o); sfera(0,0,1.48,.08,o); [tubo([(q*.5,0,.95),(q*.78,0,1.05),(q*.72,0,.7),(q*.52,0,.65)],.04,o) for q in(-1,1)]
    scritta3('CAESAR',0,-.585,.72,.2,'#fff0c0',sp=.02); [tubo([(q*.05,-.57,.45),(q*.3,-.56,.5),(q*.48,-.4,.78)],.02,'#3f6a3a') for q in(-1,1)]; spot(-2,-3,4,(0,0,.7),700,34,'#ffdf9a',.2); area(2.5,-2,2,(0,0,.7),1.5,50,'#8fb0ff'); scatti([('urna',(.4,-3.6,1.2),(0,0,.78),50,3)])
    scriv('lib_ordine','libro_o'); scriv('lib_pagine','libro_p')
    # Settecento: chi guarda l'affresco
    nuovo(); sala('#b9a27c',w=10); box(0,3.35,1.25,3.6,.12,2.9,mat('#c9a24a',.3,metal=.8),.06); box(0,3.3,1.4,3.3,.1,2.6,mat('#a9c0c4',.9),.02); box(0,3.24,1.4,3.3,.06,.5,mat('#c2a878',.9),.01)
    marinaio(0,3.15,1.75,0,.95,braccia=((-.5,-.05,1.3),(.5,-.05,1.3)),bocca='o'); guardia(-.95,3.12,1.72,25,.95,alab=0,braccia=((-.3,0,.5),(.5,-.05,.9))); guardia(.95,3.12,1.72,-25,.95,alab=0,braccia=((-.5,-.05,.9),(.3,0,.5)))
    p=omino(-1.5,.3,0,160,vest='#4a5a78',vest2='#3a4660',capk='#efe9dc',cap='lunghi',braccia=((-.2,-.45,.95),(.3,-.4,1.1))); [sfera(q*.27,.08,1.25-.1*j,.09,mat('#efe9dc',.8),par=p) for q in(-1,1) for j in range(3)]; pergamena(.05,-.52,.85,.5,.4,(-20,0,0),par=p)
    scatti([('affresco',(.5,-4.6,1.7),(0,2.5,1.95),36,4),('calze',(.1,-.2,2.2),(0,3.15,2.25),56,3.5)])
