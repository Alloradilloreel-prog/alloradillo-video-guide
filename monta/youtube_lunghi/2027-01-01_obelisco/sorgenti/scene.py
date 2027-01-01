from comp import *
A=a
# ===== A1
k='A1.0'
sc(0,'an:apre',(.45,.45,1.25),(.5,.5,1.02),i0=0,vel=11,mod='uno'); scritta(.1,A(k,'intorno',d=-.05),'330 tonnellate',1060,850,100); scritta(.5,A(k,'intorno',d=-.05),'appese a delle corde',1060,965,66,GIALLO)
sc(A(k,'appese',d=-.05),'corde_g',(.5,.5,1.05),(.5,.42,1.3))
sc(A(k,'intorno',d=-.1),'an:cgira',(.55,.55,1.15),(.5,.5,1.0))
sc(A(k,'nessuno',d=-.15),'zitti',(.5,.5,1.05),(.5,.48,1.3)); scritta(A(k,'nessuno',d=0),z(k,.35),'vietato parlare',960,955,104,GIALLO,'c')
k='A1.1'
sc(A(k,d=-.15),'cant_a',(.5,.55,1.25),(.5,.5,1.03)); cart(A(k,'millecinquecentottantasei',d=-.1),A(k,'questo',d=-.1),'Roma, 1586',s=66)
sc(A(k,'questo',d=-.12),'oggi_a',(.5,.5,1.06),(.5,.45,1.25)); scritta(A(k,'obelisco',d=0),A(k,'alto',d=-.15),'oggi, piazza San Pietro',90,960,64); sc(A(k,'alto',d=-.2),'prima_a',(.52,.42,1.15),(.52,.55,1.0)); scritta(A(k,'venticinque',d=-.1),A(k,'pesa',d=-.12),'25 metri',90,930,104)
sc(A(k,'pesa',d=-.15),'auto200',(.5,.5,1.05),(.6,.6,1.25)); scritta(A(k,'duecento',d=-.1),A(k,'va',d=.1),'= 200 automobili',90,930,92,GIALLO)
sc(A(k,'va',d=-.05),'pianta',(.5,.45,1.08),(.5,.42,1.3)); scritta(A(k,'duecentocinquanta',d=-.1),A(k,'senza',d=-.05),'250 metri',90,930,104)
sc(A(k,'senza',d=-.1),'an:girav',(.5,.5,1.05),(.5,.5,1.0),mod='uno'); scritta(A(k,'senza',d=0),z(k,.3),'niente motori',90,930,96)
k='A1.2'
sc(A(k,d=-.15),'ordine',(.5,.45,1.05),(.5,.4,1.3)); sc(A(k,'quel',d=-.15),'sputo',(.5,.5,1.05),(.52,.48,1.22)); sc(A(k,'precisa',d=-.1),'an:tromba',(.5,.5,1.0),(.55,.45,1.12),mod='uno'); sc(A(k,'capriccio',d=-.5),'affida',(.66,.4,1.3),(.68,.38,1.55))
k='A1.3'
sc(A(k,d=-.15),'an:grida',(.5,.5,1.0),(.5,.5,1.18)); scritta(A(k,'acqua',d=-.1),A(k,'a',d=-.0) if False else A(k,'roma',d=-.2),'«Acqua alle corde!»',960,960,92,GIALLO,'c')
sc(A(k,'roma',d=-.2),'secchi',(.5,.5,1.05),(.5,.5,1.2)); sc(A(k,'c',d=-.25) if False else A(k,'davvero',d=-.9),'mar_b',(.5,.45,1.05),(.5,.42,1.28)); scritta(A(k,'davvero',d=-.35),z(k,.6),'c’era davvero?',960,975,100,GIALLO,'c')
# ===== A2
k='A2.0'
sc(z('A1.3',.6),'prima_a',(.5,.55,1.3),(.5,.5,1.04)); etichetta(A(k,'sacrestia',d=-.3),A(k,'era',d=-.1),'dietro la sacrestia',960,975,62)
sc(A(k,'era',d=-.15),'prima_b',(.5,.5,1.04),(.55,.4,1.25)); scritta(A(k,'millecinquecento',d=-.05),A(k,'gli',d=-.1),'1.500 anni',90,930,110)
sc(A(k,'gli',d=-.12),'caduti',(.5,.55,1.04),(.5,.6,1.25)); sc(A(k,'questo',d=-.15),'prima_c',(.5,.5,1.25),(.5,.5,1.04)); scritta(A(k,'questo',d=0),z(k,.3),'mai caduto',90,930,110,GIALLO)
k='A2.1'
sc(A(k,d=-.15),'prima_a',(.35,.45,1.35),(.3,.45,1.5)); sc(A(k,'paolo',d=-.15),'mich_a',(.66,.5,1.35),(.6,.5,1.15)); etichetta(A(k,'paolo'),A(k,'e',d=-.1),'papa Paolo III',1180,985,64)
sc(A(k,'e',d=-.12),'mich_a',(.4,.5,1.1),(.3,.48,1.35)); etichetta(A(k,'michelangelo',n=1,d=-.1),z(k,-.2),'Michelangelo',700,985,70)
k='A2.2'
sc(A(k,d=-.25),'mich_b',(.5,.5,1.04),(.52,.45,1.25)); scritta(A(k,d=-.05),z(k,.45),'«E se si rompesse?»',960,965,100,GIALLO,'c'); scritta(A(k,d=-.05),z(k,.45),'così si racconta',90,150,56)
k='A2.3'
sc(z('A2.2',.5),'prima_b',(.5,.4,1.3),(.5,.5,1.05)); sc(A(k,'arriva',d=-.15),'affida',(.66,.42,1.5),(.64,.42,1.25)); etichetta(A(k,'sisto',d=-.05),A(k,'apre',d=-.1),'Sisto V',1290,985,78)
sc(A(k,'apre',d=-.12),'gara',(.35,.5,1.25),(.6,.5,1.08)); scritta(A(k,'cinquecento',d=-.1),A(k,'o',d=-.05),'500 concorrenti',90,190,100)
sc(A(k,'o',d=-.1),'gara_b',(.45,.5,1.04),(.6,.48,1.28)); scritta(A(k,'racconta',d=-.2),z(k,.3),'(dice lui)',1230,190,88,GIALLO)
# ===== A3
k='A3.0'
sc(z('A2.3',.6),'font_v',(.5,.5,1.3),(.5,.5,1.04)); scritta(A(k,'domenico',d=-.05),A(k,'viene',d=.9),'Domenico Fontana',90,950,100)
sc(A(k,'paesino',d=-.15),'fontana_solo',(.5,.5,1.05),(.5,.47,1.25)); sc(A(k,'davanti',d=-.15),'comm_v',(.3,.45,1.15),(.7,.45,1.15),par=10)
sc(A(k,'porta',n=1,d=-.3),'mod_a',(.5,.5,1.04),(.5,.45,1.35)); scritta(A(k,'giocattolo',d=-.15),z(k,.3),'un giocattolo?',90,930,92,GIALLO)
k='A3.1'
sc(A(k,d=-.15),'mod_b',(.5,.45,1.04),(.5,.5,1.3)); sc(A(k,'dentro',d=-.15),'an:mod',(.5,.5,1.05),(.5,.5,1.0),vel=.01,i0=1); etichetta(A(k,'piombo',d=-.15),A(k,'fontana',d=-.05),'obelisco di piombo',960,985,62)
sc(A(k,'fontana',d=-.1),'an:mod',(.5,.5,1.1),(.5,.48,1.2),vel=-14,i0=35,mod='uno'); sc(A(k,'molla',d=-.1),'an:mod',(.5,.5,1.1),(.5,.52,1.25),vel=12,i0=0,mod='uno')
k='A3.2'
sc(A(k,d=-.2),'affida',(.45,.5,1.05),(.45,.5,1.2)); cart(A(k,'lui',d=-.1),A(k,'papa',d=-.1),'vince lui',s=66)
t=A(k,'uomini',d=-.2); sc(t,'cant_g',(.5,.45,1.1),(.5,.45,1.3)); sc(A(k,'legname',d=-.15),'smonta',(.5,.5,1.05),(.55,.5,1.2)); sc(A(k,'cavalli',d=-.15),'cavallo_v',(.5,.45,1.05),(.5,.42,1.25))
sc(A(k,'ma',d=-.12),'fontana_solo',(.5,.5,1.35),(.5,.5,1.6)); sc(A(k,'adesso',d=-.15),'cant_b',(.5,.5,1.05),(.5,.4,1.3)); scritta(A(k,'mettetevi',d=-.1),z(k,.5),'tocca a voi',90,930,120,GIALLO)
# ===== B1
k='B1.0'
sc(A(k,d=-.35),'misura',(.5,.5,1.05),(.5,.45,1.3)); scritta(A(k,d=-.1),A(k,'su',d=-.05),'1. Quanto pesa?',90,170,104); sc(A(k,'su',d=-.1),'prima_b',(.5,.45,1.1),(.5,.4,1.25))
sc(A(k,'allora',d=-.1),'misura_b',(.5,.5,1.05),(.5,.42,1.25)); sc(A(k,'pesa',n=1,d=-.15),'bilancia',(.6,.5,1.05),(.72,.48,1.3)); scritta(A(k,'moltiplicazione',d=-.35),z(k,.35),'× tutto il resto',90,950,84,GIALLO)
k='B1.1'
sc(A(k,d=-.2),'cant_d',(.5,.5,1.05),(.5,.55,1.25)); scritta(A(k,d=0),A(k,'un',d=-.1),'2. Chi lo tira su?',90,170,104)
sc(A(k,'gli',d=-.12),'argano_v',(.5,.5,1.05),(.5,.5,1.2)); etichetta(A(k,'un',d=.1),A(k,'uomini',d=-.1),'l’argano',960,985,80); sc(A(k,'uomini',d=-.15),'an:girav',(.5,.5,1.0),(.5,.5,1.08),mod='uno',vel=13)
sc(A(k,'corda',d=-.15),'an:gira',(.35,.6,1.35),(.5,.5,1.0),mod='uno',vel=13); sc(A(k,'peso',d=-.2),'an:gira',(.7,.45,1.35),(.72,.42,1.3),mod='uno',vel=13,i0=14)
k='B1.2'
sc(A(k,d=-.2),'pianta',(.5,.45,1.5),(.5,.48,1.04)); scritta(A(k,'quaranta',d=-.1),A(k,'rifa',d=.0),'40 argani',90,170,120)
sc(A(k,'rifa',d=-.1),'pianta_b',(.5,.5,1.04),(.5,.45,1.18)); barra(A(k,'tirando',d=-.1),A(k,'ultimo',d=-.3),A('B1.3','cinque',d=-.1),A('B1.3','gli',d=-.1)); sc(A(k,'ultimo',d=-.35),'font_v',(.5,.5,1.05),(.52,.5,1.2))
k='B1.3'
sc(A(k,d=-.15),'font_v',(.52,.5,1.2),(.52,.5,1.3)); sc(A(k,'leva',d=-.2),'leva_a',(.5,.55,1.04),(.5,.5,1.1)); scritta(A(k,'leva',d=-.05),A(k,'cinque',d=-.15),'la leva',90,170,120)
sc(A(k,'cinque',d=-.05),'leva_a',(.55,.5,1.1),(.5,.5,1.02)); sc(A(k,'gli',d=-.15),'an:leva',(.4,.55,1.1),(.52,.52,1.02),mod='uno',vel=6.5)
# ===== B2
k='B2.0'
sc(z('B1.3',.55),'cant_d',(.5,.5,1.05),(.5,.45,1.2)); sc(A(k,'fontana',d=-.15),'cant_a',(.5,.5,1.25),(.5,.5,1.04)); sc(A(k,'obelisco',d=-.15),'cant_b',(.5,.6,1.3),(.5,.4,1.05))
sc(A(k,'coperto',d=-.25),'cerchio',(.5,.55,1.25),(.5,.5,1.5),par=12) if 0 else sc(A(k,'coperto',d=-.25),'cant_b',(.5,.5,1.9),(.52,.65,1.9)); sc(A(k,'tutta',d=-.15),'cant_d',(.5,.5,1.25),(.5,.45,1.04)); scritta(A(k,'castello',d=-.15),z(k,.3),'il «castello»',90,170,110,GIALLO)
k='B2.1'
sc(A(k,d=-.15),'pianta',(.5,.5,1.04),(.5,.45,1.25)); sc(A(k,'non',d=-.1),'pianta_b',(.45,.5,1.2),(.5,.5,1.05)); cart(A(k,'posto',d=-.2),A(k,'allora',d=-.1),'non c’è posto',s=66)
sc(A(k,'allora',d=-.1),'case_giu',(.5,.5,1.04),(.5,.52,1.25)); sc(A(k,'chiesetta',d=-.5),'varco',(.5,.5,1.05),(.5,.55,1.35)); sc(A(k,'tre',d=-.2),'chiesa_arg',(.5,.5,1.25),(.5,.5,1.04))
k='B2.2'
sc(A(k,d=-.3),'prete',(.45,.5,1.04),(.42,.48,1.3)); scritta(A(k,d=0),z(k,.5),'sì, in chiesa',960,960,104,GIALLO,'c')
# ===== B3
k='B3.0'
sc(z('B2.2',.55),'cant_f',(.45,.5,1.05),(.45,.45,1.2)); scritta(A(k,d=0),A(k,'quaranta',d=-.1),'3. La più difficile',90,170,100); sc(A(k,'quaranta',d=-.12),'pianta',(.5,.5,1.3),(.5,.45,1.04)); cart(A(k,'partire',d=-.1),A(k,'e',d=0),'tutti insieme',s=62)
sc(A(k,'se',d=-.15),'an:cgira',(.55,.55,1.2),(.5,.5,1.05)); sc(A(k,'traverso',d=-.45),'traverso',(.5,.5,1.05),(.52,.5,1.2)); sc(A(k,'viene',d=-.25),'traverso_b',(.45,.5,1.04),(.4,.55,1.25))
k='B3.1'
sc(A(k,d=-.2),'zitti',(.5,.48,1.3),(.5,.5,1.04)); scritta(A(k,'novecento',d=-.1),z(k,.3),'900 persone, zero microfoni',960,955,82,CREMA,'c')
k='B3.2'
sc(A(k,d=-.3),'fontana_solo',(.5,.5,1.1),(.5,.5,1.2)); sc(A(k,'tromba',d=-.35),'an:tromba',(.55,.5,1.0),(.6,.42,1.2),mod='uno',vel=14); scritta(A(k,'tira',d=-.35),A(k,'campana',d=-.35),'tromba = si tira',90,950,92)
sc(A(k,'campana',d=-.3),'an:camp',(.5,.45,1.0),(.45,.4,1.15)); scritta(A(k,'fermo' if 0 else 'ferma',d=-.35),z(k,.3),'campana = ci si ferma',90,950,92)
k='B3.3'
sc(A(k,d=-.15),'zitti3',(.4,.5,1.1),(.55,.5,1.15)); sc(A(k,'ecco',d=-.15),'libro_o',(.5,.5,1.04),(.6,.42,1.3))
k='B3.4'
sc(A(k,d=-.3),'ordine_b',(.5,.5,1.04),(.5,.42,1.25)); scritta(A(k,'parli',d=-.1),A(k,'sputi',d=-.1),'nessuno parli',90,950,92); scritta(A(k,'sputi',d=-.1),A(k,'faccia',d=-.1),'nessuno sputi',90,950,92); sc(A(k,'faccia',d=-.1),'libro_o2',(.55,.45,1.05),(.6,.38,1.35)); sc(A(k,'sotto',d=-.1),'ordine',(.5,.45,1.25),(.5,.4,1.5)); scritta(A(k,'gravi',d=-.2),z(k,.4),'«sotto gravi pene»',90,950,96,GIALLO)
k='B3.5'
sc(A(k,d=-.3),'sputo',(.48,.45,1.2),(.48,.42,1.5)); sc(A(k,'ecco',d=-.15),'an:tromba',(.55,.45,1.1),(.6,.42,1.2),vel=.01,i0=13); sc(A(k,'campana',d=-.5),'an:camp',(.45,.42,1.1),(.45,.4,1.2))
# ===== C1
k='C1.0'
sc(z('B3.5',.5),'messa',(.5,.5,1.05),(.5,.55,1.2)); cart(A(k,d=0),A(k,'e',d=-.1),'30 aprile 1586',s=70); sc(A(k,'novecentosette',d=-.1),'messa',(.5,.72,1.5),(.5,.66,1.3)); scritta(A(k,'novecentosette',d=0),A(k,'fanno',d=-.1),'907 uomini',90,170,110)
sc(A(k,'fanno',d=-.12),'messa_b',(.5,.5,1.04),(.55,.5,1.2)); sc(A(k,'con',d=-.15),'cavallo_v',(.5,.5,1.04),(.6,.42,1.25)); scritta(A(k,'settantacinque',d=-.1),A(k,'dietro',d=-.15),'75 cavalli',90,950,104)
sc(A(k,'dietro',d=-.25),'cant_g',(.35,.45,1.2),(.65,.45,1.2))
k='C1.1'
sc(A(k,d=-.2),'zitti3',(.6,.48,1.3),(.62,.46,1.5)); sc(A(k,'fontana',d=-.2),'font_su',(.5,.5,1.04),(.5,.42,1.25)); sc(A(k,'parte',d=-.35),'an:tromba',(.5,.5,1.0),(.6,.42,1.2),mod='uno',vel=14)
k='C1.2'
T=z('C1.1',.65); sc(T,'an:cgira',(.55,.55,1.1),(.5,.5,1.0),post=(trema(T+.3,1.6,7),)); sc(A(k,d=-.2),'libro_o',(.35,.5,1.25),(.32,.42,1.4))
k='C1.3'
sc(A(k,d=-.3),'cant_b',(.5,.5,1.05),(.5,.4,1.3),post=(trema(A(k,d=-.25),3.,12),)); scritta(A(k,d=-.1),z(k,1.1),'«Parve che tremasse la terra»',960,955,86,GIALLO,'c')
k='C1.4'
sc(A(k,d=-.15),'cerchio',(.5,.2,1.5),(.5,.3,1.5),post=(trema(A(k,d=0),3.,8),)) if 0 else sc(A(k,d=-.15),'corde_g',(.5,.5,1.05),(.5,.45,1.2),post=(trema(A(k,d=0),3.2,8),)); sc(A(k,'campana',d=-.45),'an:camp',(.5,.45,1.0),(.45,.4,1.2)); sc(A(k,'fermi',d=-.15),'zitti',(.5,.48,1.2),(.5,.48,1.25)); scritta(A(k,'fermi',d=-.05),z(k,.7),'FERMI',960,955,150,ROSSO,'c')
k='C1.5'
sc(z('C1.4',.85),'cant_b',(.5,.6,1.4),(.5,.55,1.6)); sc(A(k,'cerchi',d=-.35),'cerchio',(.5,.5,1.04),(.5,.5,1.3)); scritta(A(k,'spezzato',d=-.15),A(k,'ma',d=-.1),'spezzato',90,950,104,GIALLO)
sc(A(k,'ma',d=-.12),'cant_a',(.5,.45,1.5),(.5,.48,1.2)); sc(A(k,'riparano',d=-.15),'ripara',(.5,.5,1.04),(.5,.45,1.25)); sc(A(k,'ricomincia',d=-.3),'an:girav',(.5,.5,1.1),(.5,.5,1.0),mod='uno')
k='C1.6'
sc(A(k,d=-.2),'an:tromba',(.58,.43,1.25),(.6,.42,1.3),vel=.01,i0=12); sc(A(k,'campana',d=-.15),'an:camp',(.45,.42,1.2),(.45,.42,1.15),i0=2); sc(A(k,'tromba',n=1,d=-.15),'an:tromba',(.58,.43,1.45),(.6,.42,1.5),vel=.01,i0=13); sc(A(k,'campana',n=1,d=-.15),'an:camp',(.45,.42,1.4),(.45,.42,1.35),i0=5)
sc(A(k,'si',d=-.15),'pranzo',(.4,.55,1.2),(.6,.55,1.1))
k='C1.7'
L=A(k,d=-.1); E=A(k,'e',d=0); sc(L,'an:cgira',(.55,.55,1.15),(.5,.5,1.0)); conta([(L+i*(E-L)/8,n) for i,n in enumerate((1,2,4,6,8,10,11,12))],A(k,'alza',d=.3)); sc((L+E)/2,'cants_a',(.5,.5,1.05),(.5,.5,1.2))
sc(A(k,'obelisco',d=-.3),'sollev',(.5,.5,1.3),(.5,.5,1.04),pre=sera_); scritta(A(k,'sessanta',d=-.1),z(k,.45),'60 centimetri',90,950,120,GIALLO)
k='C1.8'
sc(A(k,d=-.15),'sollev',(.5,.5,1.1),(.5,.55,1.25),pre=sera_); sc(A(k,'ma',d=-.12),'font_sera',(.5,.45,1.05),(.5,.42,1.25)); sc(A(k,'staccarlo',d=-.2),'sollev_b',(.5,.45,1.2),(.5,.5,1.05),pre=sera_)
sc(A(k,'adesso',d=-.15),'sollev_b',(.5,.6,1.2),(.5,.62,1.4),pre=sera_); sc(A(k,'castel',d=-.35),'castel',(.5,.45,1.1),(.5,.42,1.25),pre=(sbuffi(A(k,'cannoni',d=.05),((640,360,0),(870,345,.25),(1080,345,.6),(1330,360,1.05))),),post=(trema(A(k,'cannoni',d=.05),1.6,7),)); etichetta(A(k,'castel',d=0),A(k,'cannoni',d=-.1),'Castel Sant’Angelo',960,985,64)
# ===== C2
k='C2.0'
sc(z('C1.8',.6),'an:sdraia',(.5,.5,1.0),(.52,.5,1.05),mod='uno',vel=.01,i0=0); cart(A(k,d=0),A(k,'piede',d=-.3),'una settimana dopo',s=62); t=A(k,'piede',d=-.3); sc(t,'an:sdraia',(.5,.5,1.0),(.55,.55,1.1),mod='uno',vel=max(4,34/(A(k,'e',d=0)-t)))
sc(A(k,'argani',d=-.3),'an:girav',(.5,.5,1.05),(.5,.5,1.15),mod='uno',vel=-9,i0=35); scritta(A(k,'frenare',d=-.2),A(k,'palmo',d=.3),'adesso frenano',90,950,96); sc(A(k,'palmo',d=-.25),'an:sdraia',(.6,.6,1.35),(.62,.62,1.25),mod='uno',vel=5,i0=24)
k='C2.1'
sc(A(k,d=-.15),'an:sdraia',(.6,.6,1.2),(.5,.5,1.0),vel=.01,i0=43,mod='uno'); cart(A(k,'maggio',d=-.3),A(k,'ma',n=1,d=-.15),'7 maggio: intero',k=VERDE,s=66); sc(A(k,'ma',n=1,d=-.12),'base_v',(.5,.5,1.25),(.5,.48,1.04))
k='C2.2'
sc(A(k,d=-.15),'prima_c',(.5,.5,1.04),(.5,.42,1.4)); sc(A(k,'da',d=-.15),'cant_g',(.5,.45,1.3),(.5,.45,1.5)); sc(A(k,'dentro',d=-.25),'urna',(.5,.5,1.3),(.5,.5,1.05)); scritta(A(k,'giulio',d=-.15),z(k,.35),'le ceneri di Cesare?',960,970,88,GIALLO,'c')
k='C2.3'
sc(A(k,d=-.2),'palla_a',(.5,.5,1.04),(.5,.5,1.2)); scritta(A(k,'nessuna',d=-.1),A(k,'solo',d=-.1),'nessuna traccia',90,950,96); sc(A(k,'solo',d=-.12),'palla_a',(.28,.5,1.5),(.27,.48,1.7)); sc(A(k,'fuori',d=-.2),'palla_b',(.5,.5,1.0),(.5,.5,1.06)); scritta(A(k,'saccheggiato',d=-.3),z(k,.35),'1527, il sacco di Roma',90,960,78)
# ===== C3
k='C3.0'
sc(z('C2.3',.6),'an:sdraia',(.55,.55,1.1),(.6,.55,1.25),vel=.01,i0=43,mod='uno'); sc(A(k,'romani',d=-.4),'nave_b',(.35,.4,1.5),(.4,.45,1.25)); sc(A(k,'egitto',d=-.3),'an:nave',(.5,.5,1.12),(.5,.5,1.0)); scritta(A(k,'mare',d=-.15),A(k,'su',d=.5),'per mare',90,170,110)
sc(A(k,'nave',d=-.1),'nave_b',(.5,.5,1.25),(.5,.5,1.04)); sc(A(k,'e',n=1,d=-.0) if 0 else A(k,'dritta',d=-.2),'an:nave',(.5,.55,1.1),(.5,.6,1.3)); sc(A(k,'lenticchie',d=-.35),'lentic',(.5,.45,1.5),(.5,.5,1.04)); scritta(A(k,'centinaia',d=-.1),z(k,.4),'centinaia di tonnellate',960,970,84,GIALLO,'c')
k='C3.1'
sc(A(k,d=-.15),'prima_b',(.5,.45,1.2),(.5,.4,1.35)); scritta(A(k,'non',d=-.15),A(k,'fontana',d=-.2),'mistero',90,950,110); sc(A(k,'fontana',d=-.15),'font_v',(.5,.5,1.05),(.5,.5,1.2)); sc(A(k,'scritto',d=-.1),'libro_p',(.5,.5,1.3),(.5,.5,1.04)); sc(A(k,'tenete',d=-.15),'libro_o',(.35,.5,1.1),(.3,.48,1.35)); scritta(A(k,'quel',d=-.1),z(k,.4),'occhio a questo libro',960,970,84,GIALLO,'c')
# ===== D1
k='D1.0'
sc(z('C3.1',.6),'an:sdraia',(.5,.5,1.0),(.56,.55,1.15),vel=.01,i0=43,mod='uno'); sc(A(k,'posto',d=-.3),'base_v',(.5,.5,1.05),(.45,.5,1.2)); scritta(A(k,'nove',d=-.1),A(k,'voi',d=-.1),'9 metri più in basso',90,170,92)
sc(A(k,'voi',d=-.15),'fontana_solo',(.5,.5,1.15),(.5,.48,1.35)); scritta(A(k,'che',d=-.05),A(k,'fontana',d=-.15),'voi che cosa fareste?',960,960,88,GIALLO,'c'); sc(A(k,'fontana',d=-.15),'an:rulli',(.5,.5,1.12),(.5,.5,1.02),vel=6,mod='uno'); scritta(A(k,'alza',n=1,d=-.15),z(k,.4),'alza la strada',90,170,110)
k='D1.1'
sc(A(k,d=-.15),'an:rulli',(.5,.5,1.0),(.45,.5,1.08),vel=.01,i0=26,mod='uno'); sc(A(k,'obelisco',d=-.2),'an:rullib',(.5,.5,1.0),(.48,.5,1.08),vel=8.5,mod='uno'); sc(A(k,'rulli',d=-.35),'sdr_n2',(.6,.6,1.2),(.5,.55,1.04)); sc(A(k,'intanto',d=-.15),'smonta',(.45,.5,1.15),(.55,.5,1.1))
k='D1.2'
sc(A(k,d=-.3),'an:alza',(.5,.5,1.05),(.5,.5,1.0),vel=.01,i0=0); cart(A(k,d=-.1),A(k,'stavolta',d=.3),'10 settembre 1586',s=72); sc(A(k,'pietra',d=-.25),'sdr_n2',(.5,.5,1.04),(.6,.5,1.25)); sc(A(k,'piedi',d=-.4),'an:alza',(.55,.55,1.1),(.5,.5,1.0),vel=.01,i0=3)
sc(A(k,'ottocento',d=-.15),'sdr_n',(.5,.55,1.25),(.5,.5,1.04)); scritta(A(k,'ottocento',d=0),A(k,'di',n=1,d=-.1),'800 uomini, 140 cavalli',90,170,84); sc(A(k,'messa',d=-.45),'messa_b',(.5,.5,1.2),(.5,.5,1.1)); sc(A(k,'silenzio',d=-.45),'zitti3',(.45,.5,1.04),(.5,.48,1.12)); sc(A(k,'tromba',d=-.45),'an:tromba',(.55,.45,1.1),(.6,.42,1.25),mod='uno',vel=15)
k='D1.3'
t=z('D1.2',.75); e=A(k,'sole',d=-.25); sc(t,'an:alza',(.5,.5,1.0),(.52,.48,1.08),mod='uno',vel=min(12,38/(e-t))); conta([(A(k,'una',d=-.05),1),(A(k,'due',d=-.05),2),(A(k,'dieci',d=-.05),10),(A(k,'venti',d=-.05),20),(A(k,'trenta',d=-.05),30)],A('D1.4',d=-.2)); sc(e,'tram_a',(.5,.5,1.04),(.45,.45,1.25))
k='D1.4'
sc(A(k,d=-.2),'mar_a',(.5,.5,1.25),(.5,.48,1.05)); scritta(A(k,'secondo',d=-.05),z(k,.3),'secondo la storia…',90,170,84,GIALLO)
# ===== D2
k='D2.0'
fu=[filo(x,y,1.2,.6,(200,210,220)) for x,y in((640,420),(900,300),(1120,330),(1330,300))]
sc(z('D1.4',.45),'corde',(.5,.45,1.04),(.5,.4,1.3),pre=(fu[0],fu[1],fu[2],fu[3])); sc(A(k,'stanno',d=-.15),'corde',(.55,.55,1.5),(.5,.5,1.7),pre=(fu[1],fu[2]),post=(trema(A(k,'stanno'),1.5,5),)); sc(A(k,'chi',d=-.15),'sputo',(.68,.45,1.5),(.7,.42,1.7),post=calda_); scritta(A(k,'dicono',d=-.1),A(k,'ma',d=-.1),'«dicono»',90,950,96,GIALLO); sc(A(k,'ma',d=-.12),'an:grida',(.5,.5,1.35),(.5,.5,1.1),vel=.01)
k='D2.1'
sc(A(k,d=-.2),'an:grida',(.5,.48,1.25),(.5,.46,1.5),post=(trema(A(k,d=0),1.2,6),)); scritta(A(k,d=0),z(k,.5),'«ACQUA ALLE CORDE!»',960,955,116,GIALLO,'c')
k='D2.2'
sc(A(k,d=-.4),'secchi',(.5,.5,1.04),(.5,.45,1.25)); sc(A(k,'corde',d=-.15),'corde',(.5,.5,1.3),(.5,.45,1.1)); scritta(A(k,'accorciano',d=-.2),A(k,'tornano',d=.5),'bagnate = più corte',90,950,88); sc(A(k,'obelisco',d=-.25),'an:alzas',(.5,.5,1.1),(.5,.5,1.04),mod='uno',vel=8,i0=0)
k='D2.3'
t=A(k,d=-.3); e=A('D2.4','sole',d=-.15); sc(t,'font_sera',(.5,.5,1.04),(.5,.42,1.3)); t=A(k,'cinquanta',d=-.1); sc(t,'an:alzas',(.5,.5,1.04),(.5,.48,1.1),mod='uno',vel=min(10,22/(e-t)),i0=17); conta([(A(k,d=-.05),40),(A(k,'cinquanta',d=-.05),50),(A(k,'cinquantuno',d=-.05),51),(A('D2.4',d=-.05),52)],A('D2.4','sole',d=.3))
k='D2.4'
sc(e,'piedi_a',(.5,.5,1.25),(.5,.5,1.04)); sc(A(k,'obelisco',d=-.45),'piedi_b',(.5,.62,1.35),(.5,.45,1.04)); scritta(A(k,'piedi',d=-.1),z(k,.95),'IN PIEDI',90,950,150,GIALLO)
k='D2.5'
sc(z('D2.4',.95),'piedi_c',(.5,.5,1.04),(.5,.45,1.15)); sc(A(k,'folla',d=-.25),'an:trionfo',(.5,.5,1.0),(.5,.5,1.1),vel=14); sc(A(k,'trombe',d=-.4),'trionfo_b',(.5,.5,1.04),(.5,.42,1.25)); sc(A(k,'adesso',d=-.15),'an:trionfo',(.5,.5,1.12),(.5,.5,1.0),vel=16); scritta(A(k,'rumore',d=-.3),z(k,.5),'adesso sì: rumore!',960,970,88,GIALLO,'c')
# ===== E1
k='E1.0'
sc(z('D2.5',.7),'mar_b',(.5,.45,1.25),(.5,.45,1.05)); scritta(A(k,'marinaio',d=-.1),A(k,'venisse',d=.6),'Bresca?',90,950,120); sc(A(k,'papa',d=-.3),'palme',(.7,.45,1.3),(.62,.47,1.15)); sc(A(k,'famiglia',d=-.3),'palme',(.3,.5,1.3),(.45,.5,1.04))
k='E1.1'
sc(A(k,d=-.2),'mar_a',(.5,.5,1.1),(.5,.5,1.25)); sc(A(k,'vi',d=-.25),'libro_o',(.3,.48,1.3),(.5,.5,1.04)); sc(A(k,'ferro',d=-.25),'cerchio',(.5,.5,1.1),(.5,.5,1.3)); sc(A(k,'cavalli',d=-.25),'cant_c',(.6,.45,1.2),(.62,.42,1.4)); sc(A(k,'perfino',d=-.15),'sputo',(.48,.45,1.2),(.48,.42,1.4))
sc(A(k,'del',d=-.15) if any(w=='del' for w,_ in R[k]['parole']) else A(k,'marinaio',d=-.35),'libro_p2',(.45,.5,1.04),(.6,.45,1.35)); scritta(A(k,'nemmeno',d=-.1),z(k,.5),'del marinaio, niente',960,970,96,GIALLO,'c')
k='E1.2'
sc(A(k,d=-.2),'libro_p',(.5,.5,1.2),(.5,.5,1.05)); sc(A(k,'prima',d=-.3),'affresco',(.5,.5,1.04),(.5,.45,1.2)); cart(A(k,'millesettecentoquarantaquattro',d=-.1),A(k,'e',d=-.1),'1744: 158 anni dopo',s=70); sc(A(k,'e',d=-.1),'affresco',(.5,.42,1.5),(.5,.4,1.85)); scritta(A(k,'e',d=-.25),A(k,'calze',d=-.62),'un affresco in Vaticano',960,900,68,CREMA,'c'); scritta(A(k,'e',d=.0),A(k,'calze',d=-.62),'e un erudito che lo racconta',960,990,56,GIALLO,'c'); sc(A(k,'calze',d=-.6),'calze',(.5,.5,1.05),(.5,.55,1.4)); scritta(A(k,'calze',d=-.2),A('E1.3',d=-.22),'le calze verdi',960,970,96,GIALLO,'c')
k='E1.3'
sc(A(k,d=-.2),'ordine',(.5,.45,1.1),(.5,.42,1.3)); sc(A(k,'ci',d=-.15),'libro_o2',(.58,.4,1.3),(.6,.38,1.5)); 
k='E1.4'
sc(A(k,d=-.2),'an:grida',(.5,.5,1.0),(.5,.5,1.12)); sc(A(k,'o',d=-.15),'secchi',(.5,.5,1.1),(.5,.48,1.25)); sc(A(k,'conto',d=-.35),'bilancia',(.5,.5,1.05),(.6,.5,1.2)); scritta(A(k,'conto',d=-.1),z(k,.5),'un conto fatto bene',960,970,90,GIALLO,'c')
# ===== E2
k='E2.0'
sc(z('E1.4',.6),'cavaliere',(.5,.5,1.04),(.35,.45,1.3)); sc(A(k,'riceve',d=-.15),'cavaliere',(.75,.55,1.4),(.72,.52,1.2)); scritta(A(k,'cinquemila',d=-.1),A(k,'suo',d=-.25),'5.000 scudi d’oro',90,170,92)
sc(A(k,'suo',d=-.25),'nome_a',(.5,.5,1.04),(.52,.5,1.35)); sc(A(k,'scritto',d=-.15),'nome_a',(.52,.5,1.35),(.52,.52,1.6))
k='E2.1'
sc(A(k,d=-.2),'oggi_b',(.5,.5,1.04),(.5,.42,1.2)); sc(A(k,'tirato',d=-.3),'piedi_a',(.5,.5,1.3),(.5,.5,1.1)); sc(A(k,'corde',d=-.2),'corde',(.5,.5,1.1),(.5,.45,1.2)); sc(A(k,'cavalli',d=-.25),'an:cgira',(.5,.5,1.1),(.5,.5,1.0)); sc(A(k,'ottocento',d=-.15),'zitti2',(.5,.5,1.04),(.5,.46,1.35)); scritta(A(k,'zitti',d=-.25),z(k,.6),'…zitti',960,960,120,CREMA,'c')
k='E2.2'
sc(A(k,d=-.25),'an:trionfo',(.5,.5,1.05),(.5,.5,1.0),vel=14); sc(A(k,'ditemi',d=-.2),'mar_a',(.5,.5,1.05),(.5,.48,1.3)); scritta(A(k,'avreste',d=-.1),z(k,-2.4),'voi avreste gridato?',960,960,92,GIALLO,'c'); sc(A(k,'e',n=0,d=-.1) if any(w=='e' for w,_ in R[k]['parole']) else z(k,-2.5),'an:trionfo',(.5,.5,1.1),(.5,.5,1.0),vel=14)
# ===== FINALE: video da vedere dopo a sinistra, iscrizione a destra (disegnati: non resta mai il vuoto)
TF=z('E2.2',.7); sc(TF,'piedi_a',(.5,.5,1.25),(.5,.5,1.05),par=10)
_c=None
def fine(F,q):
    global _c
    if _c is None:
        v=cv2.imread('urlo.jpg'); v=cv2.resize(v,(800,450),interpolation=cv2.INTER_AREA); l=cv2.imread('logo.png',cv2.IMREAD_UNCHANGED); _c=(v,l)
    u=ease((q-TF-.2)/.6); G=cv2.GaussianBlur(F,(0,0),9); F[:]=cv2.addWeighted(F,1-u,(G*.52).astype(np.uint8),u,0)
    if u<.3: return
    e=ease((u-.3)/.7); v,l=_c; o=F.copy(); cv2.rectangle(o,(142,322),(958,788),(220,243,255),-1); o[330:780,150:950]=v; cv2.circle(o,(1480,555),196,(220,243,255),-1,cv2.LINE_AA)
    c=(l[:,:,:3],l[:,:,3:].astype(np.float32)/255); metti(o,c,1480,555); F[:]=cv2.addWeighted(o,e,F,1-e,0)
    metti(F,sp_testo('Chi ha scritto sull’Urlo di Munch?',58,CREMA,'c'),550,262,1,e); metti(F,sp_testo('Iscrivetevi',76,GIALLO,'c'),1480,840,1,e); metti(F,sp_testo('Storie vere, ogni giorno',54,CREMA,'c'),1480,262,1,e); metti(F,sp_testo('Gratis: 30 pagine di giochi, link nella descrizione',50,CREMA,'c'),960,985,1,e)
SCR.append((TF,FINE+1,fine))
prepara()
if __name__=='__main__': print(len(SH),'inquadrature',FINE); print([ (round(s['t'],1),s['n'],round(s['t1']-s['t'],2)) for s in SH if s['t1']-s['t']<.45])
