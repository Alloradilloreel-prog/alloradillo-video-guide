from comp import *
A=a
# ===== APERTURA
k='A1.0'
sc(0,'an:corso',(.52,.56,1.25),(.5,.55,1.0),i0=6); scritta(.12,A(k,'chi',d=-.05),'Domenica\n2 dicembre 1973',90,800,104)
sc(A(k,'dicembre',d=.1),'corso_d',(.5,.62,1.35),(.5,.55,1.05))
sc(A(k,'chi',d=-.1),'auto_d',(.5,.6,1.15),(.62,.55,1.4))
sc(A(k,'rischia',d=-.1),'vigile',(.42,.42,1.0),(.36,.36,1.3)); cart(A(k,'milione',d=-.15),A('A1.1',d=-.12),'multa: fino a 1.000.000 di lire',s=66)
k='A1.1'
sc(A(k,d=-.1),'osp_a',(.62,.55,1.08),(.72,.56,1.32),pre=filo(1730,518,.55))
sc(A(k,'ospedale',d=-.15),'osp_b',(.6,.55,1.05),(.66,.52,1.28),pre=filo(1372,380,.9)); cart(A(k,'ospedale',d=.05),A(k,'legge',d=-.15),'in corsia: permesso',k=VERDE,s=66)
sc(A(k,'accanto',d=-.1),'osp_b',(.8,.42,1.55),(.78,.42,1.38),pre=filo(1372,380,.9))
sc(A(k,'legge',d=-.12),'cenere',(.55,.62,1.05),(.58,.6,1.3),pre=filo(1160,850,1.2)); scritta(A(k,'due',d=-.1),z(k,.35),'1975',1330,170,170,GIALLO)
k='A1.2'
sc(A(k,d=-.1),'corso_a',(.5,.55,1.05),(.55,.55,1.25)); scritta(A(k,'prima',d=-.1),A(k,'passiamola',d=-.1),'la prima domenica a piedi',90,930,92)
sc(A(k,'passiamola',d=-.1),'pranzo_a',(.5,.45,1.3),(.5,.5,1.05))
_t=A(k,'dieci',d=-.15); _L=['casco','lucchetto','resto_a','cartolina_b','valigie','tv_f']; _d=(A(k,'e',n=2,d=0) if False else (z(k)-_t))/len(_L)
for i,n in enumerate(_L): sc(_t+i*_d,n,(.5,.5,1.05),(.5,.5,1.16),pre=(schermo('tv_f',neve()),) if n=='tv_f' else ())
scritta(_t,z(k,.1),'10 cose normali',90,930,96,GIALLO)
k='A1.3'
sc(A(k,d=-.15),'penale',(.5,.5,1.05),(.5,.42,1.4)); sc(A(k,'non',d=-.2),'cucina_a',(.5,.5,1.2),(.5,.5,1.05),par=16); scritta(A(k,'ottantuno' if any(w=='ottantuno' for w,_ in R[k]['parole']) else 'millenovecentottantuno',d=.1),z(k,.25),'fino al 1981',90,930,92)
k='A1.4'
sc(A(k,d=-.2),'notte_a',(.5,.5,1.04),(.5,.5,1.25)); sc(A(k,'molti',d=-.1),'tv_c',(.45,.45,1.08),(.4,.4,1.3),post=bagliore(0,.12)); scritta(A(k,'tutte',d=-.1),z(k,.5),'tutte le sere?',90,930,96,GIALLO)
# ===== STRADA
k='A2.0'
sc(z('A1.4',.55),'orologio',(.5,.51,1.3),(.5,.51,1.0),pre=lancette(9.0))
sc(A(k,'mattino',d=.35),'corso_d',(.5,.3,1.3),(.5,.5,1.05)); sc(A(k,'mezzo',d=-.2),'corso_c',(.46,.45,1.08),(.5,.35,1.5))
sc(A(k,'dietro',d=-.15),'corso_e',(.45,.5,1.0),(.45,.35,1.35)); sc(A(k,'bambino',d=-.5),'an:corso',(.68,.7,1.6),(.6,.62,1.15)); sc(A(k,'ieri',d=-.3),'an:traffico',(.5,.5,1.0),(.6,.55,1.15))
k='A2.1'
sc(A(k,d=-.15),'corso_b',(.52,.55,1.35),(.5,.55,1.1)); etichetta(A(k,d=.05),A(k,'guerra',d=-.3),'Paolo, 8 anni',990,985,64)
sc(A(k,'guerra',d=-.35),'tv_f',(.33,.5,1.5),(.33,.5,1.3),pre=schermo('tv_f',petrolio(A(k,'petrolio',d=-.3)))); sc(A(k,'giorni',d=-.25),'auto_a',(.45,.55,1.3),(.45,.55,1.06)); cart(A(k,'ferme',d=-.1),A(k,'ferme',d=.95),'ferma',s=66)
sc(A(k,'ferme',d=.95),'corso_b',(.5,.42,1.65),(.5,.45,1.4)); sc(A(k,'corso',d=-.25),'an:corso',(.5,.55,1.15),(.5,.5,1.0),i0=14)
k='A2.2'
sc(A(k,d=-.15),'girano',(.5,.5,1.0),(.5,.5,1.06),par=16)
for w,x in(('medici',250),('pompieri',690),('taxi',1130),('preti',1500)): etichetta(A(k,w,d=-.05),A(k,'pochi',d=.4),{'medici':'il medico','pompieri':'il pompiere','taxi':'il tassista','preti':'il prete'}[w],x,985,54)
sc(A(k,'pochi',d=.4),'an:carrozza',(.5,.5,1.0),(.52,.4,1.22),mod='uno',vel=11); scritta(A(k,'presidente',d=-.05),z(k,.3),'8 dicembre, Roma',90,960,70)
k='A2.3'
sc(A(k,d=-.15),'pranzo_b',(.45,.45,1.15),(.45,.42,1.35)); etichetta(A(k,d=.0),A(k,'sua',d=-.1),'Aldo',870,985,80)
sc(A(k,'sua',d=-.12),'pranzo_d',(.6,.42,1.15),(.6,.4,1.35)); etichetta(A(k,'sua',d=.02),A(k,'poi',d=-.1),'Rosa',1180,985,80)
sc(A(k,'poi',d=-.15),'carla_b',(.3,.45,1.45),(.32,.42,1.7)); etichetta(A(k,'carla'),A(k,'loro',d=-.1),'Carla, 20 anni',960,985,70)
sc(A(k,'loro',d=-.15),'pranzo_a',(.5,.5,1.22),(.5,.5,1.05)); sc(A(k,'regole',d=-.3),'codice',(.55,.45,1.05),(.6,.42,1.3))
# ===== 1 e 2
k='A3.0'
sc(A(k,d=-.5),'auto_a',(.5,.5,1.02),(.48,.55,1.3)); sc(A(k,'guardateci',d=-.2),'auto_b',(.5,.5,1.05),(.5,.6,1.35))
k='A3.1'
sc(A(k,d=-.2),'auto_b',(.6,.6,1.4),(.45,.6,1.4),par=50); numero(1,A(k,d=-.15),A(k,'domenica',d=-.15),'Le cinture')
sc(A(k,'domenica',d=-.2),'auto_c',(.5,.5,1.0),(.5,.45,1.25)); sc(A(k,'volante',d=-.6),'auto_d',(.68,.55,1.6),(.66,.52,1.45)); sc(A(k,'rosa',d=-.15),'auto_d',(.38,.58,1.6),(.36,.55,1.45)); sc(A(k,'carla',d=-.15),'auto_c',(.5,.42,1.7),(.5,.44,1.5))
sc(A(k,'paolo',d=-.2),'auto_d',(.52,.42,1.75),(.52,.45,1.5)); sc(A(k,'vedere',d=-.3),'auto_c',(.5,.42,1.5),(.5,.45,1.15))
k='A3.2'
sc(A(k,'aldo',d=-.35),'an:frenata',(.5,.5,1.0),(.45,.5,1.18),mod='uno',vel=10.5); sc(A(k,'cintura',d=-.1),'auto_e',(.4,.6,1.35),(.45,.62,1.7)); scritta(A(k,'braccio',d=-.1),z(k,.45),'il braccio della mamma',90,950,86,GIALLO)
k='A3.3'
sc(A(k,d=-.2),'auto_b',(.45,.55,1.3),(.5,.55,1.05)); cart(A(k,'ottantanove',d=-.2),A(k,'paolo',d=-.12),'obbligatorie dal 1989',s=66)
sc(A(k,'paolo',d=-.15),'an:traffico',(.72,.68,1.7),(.68,.62,1.35),i0=20); scritta(A(k,'paolo',d=-.05),A(k,'inizio',d=-.35),'nel 1989 avrà 24 anni',90,940,84); sc(A(k,'inizio',d=-.35),'auto_d',(.5,.55,1.1),(.5,.55,1.3))
k='A3.4'
sc(A(k,d=-.2),'casco',(.45,.5,1.05),(.5,.5,1.25)); numero(2,A(k,d=-.15),A(k,'negli',d=-.2),'Il casco')
sc(A(k,'negli',d=-.2),'carla_b',(.5,.45,1.25),(.6,.5,1.05)); scritta(A(k,'negli',d=-.05),A(k,'perfettamente',d=-.45),'negli altri giorni',90,950,84,GIALLO); sc(A(k,'capelli',d=-.35),'an:moto',(.5,.45,1.0),(.52,.42,1.3)); sc(A(k,'perfettamente',d=-.3),'moto',(.52,.35,1.6),(.52,.38,1.35)); cart(A(k,'perfettamente',d=-.2),A(k,'obbligo',d=-.4),'senza casco: in regola',k=VERDE,s=62)
sc(A(k,'obbligo',d=-.4),'casco',(.5,.5,1.35),(.5,.5,1.1)); cart(A(k,'ottantasei',d=-.15),A(k,'motorino',d=-.4),'obbligatorio dal 1986',s=66); sc(A(k,'motorino',d=-.4),'an:moto',(.52,.45,1.02),(.54,.42,1.3),i0=10)
# ===== 3
k='B1.0'
sc(A(k,d=-.6),'orologio',(.5,.51,1.2),(.5,.51,1.02),pre=lancette(9.0,10.0,A(k,d=-.5),.9)); sc(A(k,'rosa',d=-.15),'tel_a',(.55,.5,1.05),(.5,.42,1.25)); sc(A(k,'alza',d=-.15),'tel_b',(.45,.5,1.05),(.42,.42,1.3)); sc(A(k,'niente',d=-.2),'tel_b',(.35,.42,1.75),(.35,.42,1.9))
k='B1.1'
sc(A(k,d=-.15),'tel_c',(.5,.5,1.1),(.5,.5,1.25)); sc(A(k,'vicina',d=-.25),'an:vicina',(.5,.5,1.0),(.52,.42,1.25))
k='B1.2'
sc(A(k,d=-.15),'an:case',(.5,.5,1.0),(.5,.5,1.05)); numero(3,A(k,d=-.1),A(k,'chiamava',d=-.35),'Il telefono a metà')
sc(A(k,'chiamava',d=-.35),'an:case',(.27,.6,1.7),(.72,.6,1.7)); sc(A(k,'linea',d=-.3),'an:case',(.5,.5,1.0),(.5,.55,1.12)); scritta(A(k,'linea',d=-.2),A(k,'pagava',d=-.35),'due famiglie, una linea',960,960,80,GIALLO,'c'); sc(A(k,'pagava',d=-.3),'an:vicina',(.55,.45,1.3),(.5,.5,1.05),i0=5); sc(A(k,'altra',d=-.25),'tel_a',(.5,.4,1.6),(.48,.4,1.35))
sc(A('B1.3',d=-.4),'tel_b',(.38,.45,1.3),(.36,.44,1.5),pre=parla('tel_b2','B1.3'))
k='B1.4'
sc(A(k,d=-.2),'lucchetto',(.5,.5,1.05),(.52,.48,1.3)); sc(A(k,'lucchetto',d=-.15),'lucchetto_b',(.5,.5,1.05),(.5,.55,1.25)); sc(A(k,'metteva',d=-.35),'chiave',(.4,.5,1.05),(.38,.42,1.3))
k='B1.5'
sc(A(k,d=-.2),'tel_d',(.5,.5,1.12),(.5,.5,1.02)); sc(A(k,'telefono',d=-.3),'an:case',(.27,.6,1.75),(.27,.6,1.5)); sc(A(k,'linea',d=-.3),'an:case',(.73,.6,1.75),(.73,.6,1.5)); sc(A(k,'chiave',d=-.3),'chiave',(.45,.4,1.5),(.43,.4,1.85))
# ===== 4
k='B2.0'
sc(A(k,d=-.35),'tel_a',(.48,.45,1.35),(.5,.5,1.05)); sc(A(k,'ma',d=-.15),'bar_a',(.45,.5,1.0),(.5,.5,1.2)); sc(A(k,'avanti',d=-.35),'bar_a',(.5,.55,1.75),(.47,.5,1.5)); sc(A(k,'scopre',d=-.25),'bar_b',(.6,.45,1.05),(.62,.4,1.3))
k='B2.1'
sc(A(k,d=-.15),'resto_a',(.5,.5,1.05),(.5,.55,1.2)); numero(4,A(k,d=-.1),A(k,'quegli',d=-.3),'Il resto in caramelle')
sc(A(k,'quegli',d=-.3),'bar_b',(.6,.42,1.35),(.55,.5,1.08)); sc(A(k,'invece',d=-.2),'resto_b',(.3,.45,1.5),(.38,.45,1.3)); sc(A(k,'francobollo',d=-.3),'resto_b',(.75,.55,1.7),(.72,.55,1.45))
k='B2.2'
sc(A(k,d=-.15),'bar_a',(.6,.45,1.25),(.55,.48,1.05)); sc(A(k,'due',d=-.2),'assegni',(.5,.5,1.4),(.5,.5,1.05)); scritta(A(k,'due',d=-.05),A(k,'banche',d=-.1),'1975',90,930,120,GIALLO); sc(A(k,'miniassegni' if any(w=='miniassegni' for w,_ in R[k]['parole']) else 'mini',d=-.3),'assegni',(.45,.45,1.6),(.5,.48,1.4)); scritta(A(k,'miniassegni',d=-.1),A(k,'miniassegni',d=1.6),'i miniassegni',90,940,100); sc(A(k,'miniassegni',d=1.6),'assegni',(.2,.6,1.5),(.4,.55,1.2)); scritta(A(k,'cassetto',d=-.7),z(k,.6),'ne avete ancora uno?',90,940,86,GIALLO)
k='B2.3'
sc(A(k,d=-.2),'tre_caramelle',(.5,.5,1.05),(.55,.5,1.3)); sc(A(k,'gettone',d=-.3),'tre_caramelle',(.42,.4,1.7),(.42,.4,1.9))
# ===== 5
k='B3.0'
sc(A(k,d=-.5),'orologio',(.5,.51,1.2),(.5,.51,1.02),pre=lancette(10,13,A(k,d=-.45),.8)); sc(A(k,'tutti',d=-.15),'pranzo_a',(.5,.5,1.0),(.5,.48,1.2)); sc(A(k,'aldo',d=-.15),'pranzo_b',(.5,.5,1.05),(.45,.42,1.35))
k='B3.1'
sc(A(k,d=-.15),'codice',(.5,.5,1.05),(.62,.45,1.25)); numero(5,A(k,d=-.1),A(k,'marito',d=-.3),'Il capofamiglia'); sc(A(k,'marito',d=-.25),'codice_b',(.5,.5,1.05),(.45,.45,1.25)); sc(A(k,'moglie',d=-.35),'pranzo_d',(.55,.45,1.1),(.6,.4,1.4)); sc(A(k,'dovunque',d=-.25),'valigie',(.5,.5,1.05),(.45,.5,1.2))
k='B3.2'
sc(A(k,d=-.15),'valigie',(.36,.36,1.9),(.36,.36,2.15)); cart(A(k,d=.0),A(k,'se',d=-.15),'obbligata',s=84); sc(A(k,'se',d=-.2),'pranzo_b',(.45,.4,1.5),(.45,.4,1.3)); sc(A(k,'rosa',d=-.2),'valigie',(.4,.5,1.4),(.52,.5,1.15)); sc(A(k,'legge',d=-.25),'codice_b',(.4,.4,1.3),(.4,.4,1.5))
sc(A('B3.3',d=-.75),'an:sale',(.5,.5,1.0),(.45,.45,1.2),mod='uno',vel=9.5)
k='B3.4'
sc(A(k,d=-.2),'pranzo_a',(.5,.5,1.25),(.5,.5,1.05)); cart(A(k,'settantacinque',d=-.2),A(k,'aldo',d=-.4),'1975: pari per legge',k=VERDE,s=62); sc(A(k,'aldo',d=-.5),'pranzo_c',(.45,.5,1.1),(.42,.58,1.75))
# ===== 6 e 7
k='C1.0'
sc(A(k,d=-.45),'carla_b',(.28,.4,1.9),(.3,.4,1.65)); sc(A(k,'fidanzato',d=-.3),'carla_b',(.4,.5,1.2),(.5,.5,1.02)); sc(A(k,'deve',d=-.35),'carla_a',(.5,.5,1.02),(.5,.45,1.2))
k='C1.1'
sc(A(k,d=-.15),'carla_a',(.5,.55,1.45),(.5,.5,1.25)); numero(6,A(k,d=-.1),A(k,'diventa',d=-.3),"Minorenni a vent'anni"); sc(A(k,'diventa',d=-.35),'torta',(.5,.5,1.35),(.5,.5,1.05)); sc(A(k,'prima',d=-.2),'urna',(.75,.5,1.5),(.72,.5,1.3)); sc(A(k,'per',d=-.2),'carla_a',(.25,.45,1.7),(.75,.45,1.7),par=20)
k='C1.2'
sc(A(k,d=-.2),'urna',(.7,.5,1.2),(.75,.5,1.4)); cart(A(k,'diciotto',d=-.1),A(k,'carla',d=-.15),'maggiorenni a 18: marzo 1975',s=60); sc(A(k,'carla',d=-.2),'torta',(.3,.42,1.55),(.25,.42,1.8))
k='C1.3'
sc(A(k,d=-.2),'carla_b',(.46,.4,1.9),(.46,.4,1.65)); sc(A(k,'troppo',d=-.2),'urna',(.8,.5,1.7),(.76,.5,1.45)); sc(A(k,'quello',d=-.2),'cartolina',(.5,.5,1.02),(.6,.5,1.25))
k='C1.4'
sc(A(k,d=-.2),'cartolina',(.65,.5,1.4),(.66,.5,1.2)); numero(7,A(k,d=-.15),A(k,'arriva',d=-.2),'La cartolina',250,830); sc(A(k,'arriva',d=-.25),'cartolina_b',(.45,.5,1.05),(.5,.45,1.3)); sc(A(k,'sono',d=-.25),'an:saluto',(.5,.5,1.0),(.48,.45,1.2)); scritta(A(k,'quindici',d=-.1),z(k,.35),'almeno 15 mesi',90,950,92)
k='C1.5'
sc(A(k,d=-.15),'urna',(.5,.5,1.02),(.4,.55,1.1)); sc(A(k,'fucile',d=-.35),'urna',(.2,.62,1.6),(.22,.62,1.45)); sc(A(k,'scheda',d=-.35),'urna',(.76,.5,1.6),(.75,.5,1.42)); sc(A(k,'obbligo',d=-.3),'an:saluto',(.55,.42,1.5),(.5,.5,1.1),i0=6); cart(A(k,'inizio',d=-.2),A(k,'quanti',d=-.2),'leva sospesa dal 2005',s=62); sc(A(k,'quanti',d=-.25),'cartolina_b',(.6,.45,1.4),(.5,.5,1.05)); scritta(A(k,'ricevuto',d=-.3),z(k,.5),'la vostra, in che anno?',90,950,84,GIALLO)
# ===== 8
raggio=np.zeros((270,480),np.float32); cv2.fillConvexPoly(raggio,np.array([(240,-60),(152,57),(328,57)],np.int32),1.); 
def cinema(F,t):
    F=nebbia(F,t,.42,(190,196,205)); b=np.zeros((270,480),np.float32); cv2.fillConvexPoly(b,np.array([(150,56),(328,56),(270,270),(215,270)],np.int32),1.); b=cv2.GaussianBlur(b,(0,0),12); return nebbia(F,t*1.6,.34,(236,240,246),b)
FILM=schermo('cine_a',tv_foto('an:tramonto',.42,.42,1.7),1.1)
k='C2.0'
sc(A(k,d=-.5),'orologio',(.5,.51,1.2),(.5,.51,1.02),pre=lancette(13,16,A(k,d=-.45),.8)); sc(A(k,'va',d=-.2),'tramonto_b',(.5,.5,1.2),(.5,.5,1.04)); sc(A(k,'fa',d=-.25),'cine_a',(.5,.45,1.0),(.5,.42,1.25),pre=(FILM,cinema),par=18)
k='C2.1'
CI=(filo(615,926-810+0,0.0),)
sc(A(k,d=-.2),'cine_b',(.5,.5,1.05),(.45,.5,1.2),pre=filo(555,612,1.),post=lambda F,t:nebbia(np.clip(F*1.25,0,255).astype(np.uint8),t,.26)); numero(8,A(k,d=-.15),A(k,'platea',d=-.35),'Al cinema si fuma')
sc(A(k,'platea',d=-.35),'cine_c',(.4,.5,1.05),(.5,.45,1.2),pre=filo(393,412,1.3),post=lambda F,t:nebbia(np.clip(F*1.25,0,255).astype(np.uint8),t,.2)); sc(A(k,'paolo',d=-.1),'cine_c',(.62,.5,1.5),(.6,.45,1.75),post=lambda F,t:nebbia(np.clip(F*1.25,0,255).astype(np.uint8),t,.26)); sc(A(k,'film',d=-.25),'cine_a',(.5,.4,1.35),(.5,.38,1.6),pre=(FILM,cinema),post=lambda F,t:nebbia(F,t,.3))
sc(A('C2.2',d=-.2),'classe',(.5,.5,1.04),(.52,.42,1.4),pre=filo(1062,482,.6)); scritta(A('C2.2','maestro',d=-.2),z('C2.2',.4),'anche in classe',90,950,92)
k='C2.3'
sc(A(k,d=-.2),'cenere',(.55,.6,1.25),(.52,.55,1.05),pre=filo(1160,850,1.2)); cart(A(k,'novembre',d=-.1),A(k,'bar',d=-.4),'novembre 1975',960,850,66); scritta(A(k,'novembre',d=.7),A(k,'bar',d=-.35),"tranne i cinema con l'aria condizionata",960,985,78,CREMA,'c'); sc(A(k,'bar',d=-.45),'bar_a',(.55,.45,1.3),(.5,.5,1.05),post=lambda F,t:nebbia(F,t,.22)); cart(A(k,'gennaio',d=-.2),z(k,.45),'10 gennaio 2005',s=66)
k='C2.4'
sc(A(k,d=-.2),'cine_b',(.45,.45,1.3),(.5,.5,1.05),pre=filo(555,612,1.),post=lambda F,t:nebbia(np.clip(F*1.3,0,255).astype(np.uint8),t,.3)); sc(A(k,'siete',d=-.2),'pranzo_a',(.5,.45,1.25),(.5,.45,1.45)); scritta(A(k,'iscrivetevi',d=-.1),z(k,.75),'iscrivetevi, siete dei nostri',960,960,78,GIALLO,'c')
# ===== 9
SERA=tv_foto('an:tramonto',.42,.42,1.7)
k='C3.0'
sc(A(k,d=-.35),'notte_a',(.5,.5,1.25),(.5,.5,1.04)); sc(A(k,'lampione',d=-.45),'notte_b',(.5,.45,1.05),(.45,.5,1.25)); sc(A(k,'casa',d=-.25),'tv_a',(.5,.5,1.02),(.5,.45,1.25),pre=schermo('tv_a',SERA),post=bagliore(0))
k='C3.1'; c0=A(k,'canali',d=-.5); COL=A(k,'colore',d=-.1); OFF=A(k,'telecomando',d=-.35)
sc(A(k,d=-.2),'tv_f',(.45,.5,1.0),(.42,.5,1.15),pre=schermo('tv_f',cambia((0,tv_foto('an:traffico',.5,.5,1.1)),(c0+.55,tv_foto('an:corso',.5,.5,1.2)),(COL-.05,tv_foto('an:corso',.5,.5,1.2,col=lambda t:ease((t-COL)/1.0)))))); numero(9,A(k,d=-.15),A(k,'due',d=-.15) if False else A(k,'canali',d=.55),'Due canali'); scritta(A(k,'bianco',d=-.1),COL-.1,'in bianco e nero',90,960,84)
sc(COL-.05,'tv_f',(.33,.5,1.3),(.33,.5,1.1),pre=schermo('tv_f',tv_foto('an:corso',.5,.5,1.2,col=lambda t:ease((t-COL)/1.0)))); cart(A(k,'settantasette',d=-.2),OFF,'a colori dal 1977',s=66)
CB=lambda x:schermo('an:manopola',cambia((0,tv_foto('an:traffico',.5,.5,1.1)),(x,SERA),(x+1.1,tv_foto('an:corso',.5,.5,1.2)),(x+2.3,SERA)))
sc(OFF,'tv_c',(.5,.45,1.05),(.5,.42,1.25),post=bagliore(0,.12)); sc(A(k,'otto',d=-.6),'an:manopola',(.55,.5,1.0),(.6,.52,1.2),pre=CB(A(k,'otto',d=.3))); scritta(A(k,'chiamava',d=-.1),z(k,.35),'il telecomando',1130,950,84,GIALLO)
sc(A('C3.2',d=-.3),'tv_c',(.52,.42,1.55),(.52,.4,1.7),post=bagliore(0,.12)); sc(z('C3.2',-.25),'an:manopola',(.45,.5,1.3),(.45,.5,1.15),pre=CB(z('C3.2',.0)))
k='C3.3'; SI=A(k,'carosello',d=-.2)
sc(SI-.1,'tv_f',(.33,.5,1.35),(.33,.5,1.15),pre=schermo('tv_f',sipario(SI+.3))); sc(A(k,'dieci',d=-.2),'tv_a',(.5,.45,1.2),(.5,.4,1.55),pre=schermo('tv_a',sipario(0)),post=bagliore(0)); sc(A(k,'dopo',d=-.3),'tv_g',(.5,.45,1.1),(.5,.42,1.3),post=bagliore(0,.12)); sc(A(k,'bambini',d=-.3),'letto',(.5,.5,1.05),(.55,.42,1.3))
k='C3.4'
sc(A(k,d=-.2),'letto',(.58,.4,1.6),(.55,.42,1.4)) if False else sc(A(k,d=-.2),'notte_b',(.5,.5,1.25),(.5,.5,1.05)); sc(A(k,'undici',d=-.35),'orologio',(.5,.51,1.12),(.5,.51,1.0),pre=lancette(22.75)); sc(A(k,'televisione',d=-.35),'tv_f',(.33,.5,1.3),(.33,.5,1.12),pre=schermo('tv_f',cartello('Fine delle\ntrasmissioni','buonanotte'))); sc(A(k,'risparmiare',d=-.4),'tv_a',(.5,.45,1.3),(.5,.45,1.1),pre=schermo('tv_a',cartello('Fine delle\ntrasmissioni','buonanotte')),post=bagliore(0,.05))
k='C3.5'
def spegni(t0):
    base=cartello('Fine delle\ntrasmissioni','buonanotte')
    def g(t):
        u=(t-t0)/.28; x=base(t)
        if u<0: return x
        im=np.zeros((480,640,3),np.float32); im[:]=14
        if u<1: h=max(3,int(480*(1-ease(u)))); y=240-h//2; im[y:y+h]=cv2.resize(x,(640,h))*1.3
        elif u<2.4: cv2.circle(im,(320,240),int(12*(2.4-u))+2,(235,235,235),-1)
        return im
    return g
sc(z('C3.4',.25),'tv_f',(.33,.5,1.12),(.33,.5,1.18),pre=schermo('tv_f',spegni(z('C3.4',.55)))); sc(A(k,d=.1),'tv_e',(.5,.5,1.1),(.5,.5,1.02),post=lambda F,t:np.clip(F*1.5,0,255).astype(np.uint8)); sc(A(k,'e',d=-.2),'notte_b',(.5,.45,1.05),(.5,.55,1.3))
NEBBIE.append((z(k,.15),z(k,1.15)))
# ===== 10, sobrio
k='D1.0'
sc(z('C3.5',1.15),'cucina_a',(.5,.5,1.0),(.5,.48,1.2),buio=1.4,par=16); sc(A(k,'ci',d=-.2),'cucina_c',(.5,.45,1.05),(.48,.42,1.2),par=16); sc(A(k,'questa',d=-.4),'cucina_b',(.5,.45,1.05),(.52,.42,1.2),par=16)
k='D1.1'
sc(A(k,d=-.3),'penale',(.5,.5,1.02),(.52,.42,1.25),par=18); numero(10,A(k,d=-.2),A(k,'uomo',d=-.35),'',250,250,sobrio=1); scritta(A(k,'uomo',d=-.2),A(k,'anche',d=-.4),'codice penale, articolo 544',90,960,66); sc(A(k,'poi',d=-.3),'cucina_b',(.55,.42,1.3),(.55,.42,1.42),par=14); sc(A(k,'anche',d=-.3),'ragazza',(.5,.55,1.3),(.5,.52,1.05),par=12); sc(A(k,'chiamavano',d=-.35),'cucina_c',(.45,.42,1.3),(.45,.42,1.45),par=14); scritta(A(k,'matrimonio',d=-.1),z(k,.45),'«matrimonio riparatore»',960,960,80,CREMA,'c')
sc(A('D1.2',d=-.35),'cucina_b',(.55,.42,1.45),(.55,.42,1.6),par=14)
k='D1.3'
sc(A(k,d=-.2),'cucina_a',(.5,.48,1.3),(.5,.48,1.1),par=16); sc(A(k,'nome',d=-.35),'penale',(.5,.42,1.4),(.5,.45,1.2),par=16); scritta(A(k,'nome',d=-.2),z(k,.3),'articolo 587: da 3 a 7 anni',90,960,66)
k='D1.4'
sc(A(k,d=-.2),'ragazza',(.5,.55,1.0),(.5,.5,1.25),par=10); scritta(A(k,d=.3),A(k,'lui',d=-.3),'Sicilia, 1966',90,960,72); sc(A(k,'lui',d=-.3),'notte_a',(.5,.55,1.1),(.5,.5,1.25)); sc(A(k,'legge',d=-.3),'penale',(.5,.45,1.15),(.5,.45,1.3),par=16)
k='D1.5'
sc(A(k,d=-.2),'penale',(.52,.4,1.5),(.5,.45,1.25),par=16); scritta(A(k,'agosto',d=-.1),A(k,'quindici',d=-.3),'agosto 1981',90,960,84); sc(A(k,'quindici',d=-.3),'ragazza',(.5,.5,1.15),(.5,.55,1.0),par=10)
NEBBIE.append((z(k,1.4),z(k,2.3))); scritta(A(k,'quindici',d=-.2),z(k,2.2),'numero antiviolenza: 1522',960,960,84,CREMA,'c')
# ===== finale
k='D2.0'
TG=tg()
sc(z('D1.5',2.3),'alba',(.5,.5,1.0),(.5,.55,1.15),buio=.9); sc(A(k,'ancora',d=-.3),'corso_d',(.5,.4,1.2),(.5,.55,1.05)); sc(A(k,'quella',d=-.2),'tv_a',(.5,.5,1.02),(.5,.47,1.2),pre=schermo('tv_a',neve()),post=bagliore(0)); sc(A(k,'tutte',d=-.3),'tv_c',(.45,.45,1.15),(.45,.43,1.3),post=bagliore(0,.12))
k='D2.1'
sc(A(k,d=-.2),'tv_f',(.33,.5,1.35),(.33,.5,1.12),pre=schermo('tv_f',TG)); sc(A(k,'cominciava',d=-.4),'orologio',(.5,.51,1.12),(.5,.51,1.04),pre=lancette(20.5)); scritta(A(k,'cominciava',d=-.2),A(k,'mandare',d=-.35),'20:30',1330,880,150)
sc(A(k,'mandare',d=-.3),'letto',(.5,.5,1.05),(.54,.45,1.2)); T8=A(k,'anticipa',d=-.3); sc(T8,'orologio',(.5,.51,1.04),(.5,.51,1.14),pre=lancette(20.5,20.0,T8+.15,.9)); scritta(A(k,'otto',n=1,d=-.05),A('D2.2',d=-.12),'20:00',1330,880,170,GIALLO)
k='D2.2'
sc(A(k,d=-.1),'notte_b',(.5,.5,1.05),(.5,.5,1.22)); sc(A(k,'passato',d=-.4),'tv_a',(.5,.45,1.3),(.5,.4,1.6),pre=schermo('tv_a',TG),post=bagliore(0)); sc(A(k,'otto',d=-.6),'tv_c',(.5,.45,1.05),(.5,.42,1.25),post=bagliore(0,.12)); scritta(A(k,'ancora',d=-.2),z(k,.4),'il telegiornale delle otto',90,960,84,GIALLO)
k='D2.3'
sc(A(k,d=-.2),'corso_c',(.5,.45,1.2),(.5,.45,1.05)); cart(A(k,'giugno',d=-.1),A(k,'macchine',d=-.25),'2 giugno 1974',s=66); sc(A(k,'macchine',d=-.3),'an:traffico',(.45,.5,1.0),(.5,.52,1.1),vel=11,mod='uno'); sc(A(k,'paolo',d=-.2),'an:traffico',(.75,.66,1.6),(.75,.66,1.85),i0=44,vel=.01)
k='D2.4'
sc(A(k,d=-.25),'pranzo_a',(.5,.5,1.05),(.5,.47,1.25)); sc(A(k,'stasera',d=-.3),'tv_f',(.4,.5,1.1),(.35,.5,1.25),pre=schermo('tv_f',TG)); sc(A(k,'pensate',d=-.25),'an:corso',(.35,.5,1.1),(.35,.42,1.5),i0=4)
k='D2.5'
sc(A(k,d=-.2),'an:tramonto',(.5,.5,1.25),(.5,.5,1.05),vel=10,mod='uno'); sc(A(k,'bicicletta',d=-.25),'corso_e',(.45,.4,1.3),(.45,.45,1.05)); sc(A(k,'affacciati',d=-.35),'notte_a',(.3,.35,1.5),(.35,.4,1.3)); sc(A(k,'raccontatelo',d=-.25),'pranzo_a',(.5,.45,1.4),(.5,.5,1.1)); sc(A(k,'undicesima',d=-.7),'an:tramonto',(.5,.5,1.05),(.5,.5,1.12),vel=10,i0=20,mod='uno'); scritta(A(k,'undicesima',d=-.3),z(k,.5),"l'undicesima cosa?",960,960,92,GIALLO,'c')
# ===== schermata finale: niente cornici vuote, copertina e labbra disegnate
FF=z('D2.5',.9)
def finale():
    im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im); ox,oy,ow,oh=150,330,800,450
    d.rounded_rectangle((ox-22,oy-22,ox+ow+22,oy+oh+22),26,fill='#fbf3e0'); v=Image.open('/home/claude/alloradillo-video-guide/monta/youtube_lunghi/2026-12-26_vermeer/copertina.jpg').convert('RGB').resize((ow,oh),Image.LANCZOS); im.paste(v,(ox,oy))
    r=156; cx,cy=1480,oy+oh//2; d.ellipse((cx-r-14,cy-r-14,cx+r+14,cy+r+14),fill='#fbf3e0'); l=Image.open('/home/claude/alloradillo-video-guide/monta/motore_short/labbra.png').convert('RGBA'); b=Image.new('RGBA',l.size,'#ffffff'); b.alpha_composite(l); b=b.convert('RGB').resize((2*r,2*r),Image.LANCZOS); m=Image.new('L',(8*r,8*r)); ImageDraw.Draw(m).ellipse((0,0,8*r-1,8*r-1),fill=255); im.paste(b,(cx-r,cy-r),m.resize((2*r,2*r),Image.LANCZOS))
    d.text((ox+ow/2,oy-100),"C'era qualcuno nel muro",font=font(66),fill=CREMA,anchor='mm'); d.text((cx,oy-100),'Iscrivetevi',font=font(66),fill=GIALLO,anchor='mm'); d.text((W/2,930),'Gratis: 30 pagine di giochi da stampare, link in descrizione',font=font(60),fill=CREMA,anchor='mm'); return _np(_ombra(im,20,.8))
from comp import _np,_ombra
sc(FF-.4,'tramonto_a',(.5,.5,1.02),(.5,.48,1.22),post=lambda F,t:cv2.addWeighted(F,1-.66*ease((t-FF)/.5),cv2.GaussianBlur(cv2.resize(F,(480,270)),(0,0),1+5*ease((t-FF)/.5)).repeat(4,0).repeat(4,1) if t<FF else cv2.resize(cv2.GaussianBlur(cv2.resize(F,(480,270)),(0,0),1+5*ease((t-FF)/.5)),(W,H)),.12*ease((t-FF)/.5),0))
_f=finale(); SCR.append((FF,FINE,lambda F,t:metti(F,_f,W/2,H/2,1,ease((t-FF)/.4)))); NEBBIE.append((FINE-1.2,FINE))
prepara()
