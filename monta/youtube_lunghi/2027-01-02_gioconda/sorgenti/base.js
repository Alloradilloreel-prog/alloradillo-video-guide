// Motore «grafica a ritmo»: scene HTML agganciate alle parole della voce. window.vai(t) disegna l'istante t.
const TL=gsap.timeline({paused:true}), SCENE=[], SUONI=[]; let CUR=null,ORD=0;
const V=Object.fromEntries(TEMPI.righe.map(r=>[r.id,r]));
const nz=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[’']/g,' ').split(/[^a-z0-9]+/).filter(Boolean);
function a(id,w,n=0,d=0){const r=V[id]; if(!r) throw 'riga '+id; if(w===undefined||w==='') return r.t0+d; if(typeof w==='number') return r.t0+w;
  let k=nz(w)[0], m=r.parole.filter(p=>p[0]===k); if(!m.length) m=r.parole.filter(p=>p[0].startsWith(k)); if(m.length<=n) {console.error(`parola «${w}» (${n}) non c'è in ${id}`);return r.t1+d} return m[n][1]+d;}
const z=(id,d=0)=>V[id].t1+d;
const su=(k,t,g=1)=>SUONI.push([k,+t.toFixed(3),g]);
function el(css={},cls='',html='',p=CUR.el){const e=document.createElement('div');e.className=cls;e.innerHTML=html;e.style.position='absolute';stile(e,css);p.appendChild(e);return e}
function stile(e,c){for(const k in c){let v=c[k]; if(typeof v==='number'&&!['opacity','zIndex','fontWeight','lineHeight'].includes(k)) v+='px'; e.style[k]=v}}
// scena da t0 a t1; entra: 'taglio' | 'su' | 'sx' | 'dx' | 'cerchio'
function sc(t0,t1,bg,fn,entra='taglio'){const e=document.createElement('div');e.className='sc'+(bg===GIALLO?' gi':'');e.style.background=bg;e.style.zIndex=++ORD;document.getElementById('stage').appendChild(e);
  CUR={el:e,t0,t1,entra};SCENE.push(CUR);fn(t0,t1);
  const d=.34; if(entra!=='taglio'){const C={su:['inset(100% 0 0 0)','inset(0% 0 0 0)'],sx:['inset(0 0 0 100%)','inset(0 0 0 0%)'],dx:['inset(0 100% 0 0)','inset(0 0% 0 0)'],cerchio:['circle(0% at 50% 50%)','circle(75% at 50% 50%)']}[entra];
    TL.fromTo(e,{clipPath:C[0]},{clipPath:C[1],duration:d,ease:'power3.inOut'},t0); su('fruscio',t0,.6)} }
const img=(src,x,y,w,h,css={},cls='',p)=>el({left:x,top:y,width:w,height:h,backgroundImage:`url(im/${src})`,...css},'im '+cls,'',p||CUR.el);
// foto che si muove piano dentro la sua cornice; da/a = [scala, x%, y%]
function kb(src,x,y,w,h,da=[1,0,0],aa=[1.08,0,0],css={},cls='',t0=CUR.t0,t1=CUR.t1+.4){const b=el({left:x,top:y,width:w,height:h,overflow:'hidden',...css},cls);const i=el({inset:0,backgroundImage:`url(im/${src})`,backgroundPosition:css.pos||'center'},'im ab','',b);
  TL.fromTo(i,{scale:da[0],xPercent:da[1],yPercent:da[2]},{scale:aa[0],xPercent:aa[1],yPercent:aa[2],duration:t1-t0,ease:'none'},t0);b.i=i;return b}
const fam={an:'an',fr:'fr'};
// testo: *parola* = evidenziata in giallo; _parola_ = corsivo
function txt(s,x,y,size,css={},f='an'){const ev=(f==='an'?'an':'fr');
  const h=(s.match(/\*[^*]+\*[.,:;?!»]*|\n| |[^ \n*]+/g)||[]).map(w=>w===' '?'<span class="s"> </span>':w==='\n'?'<br>':w[0]==='*'?w.replace(/^\*(.*)\*(.*)$/,`<span class="w"><span class="hl${/[ÀÈÉÌÒÙ]/.test(w)?' ac':''}">$1</span>$2</span>`):`<span class="w">${w}</span>`).join('').replace(/_([^_]*?)_/g,'<i>$1</i>');
  return el({left:x,top:y,fontSize:size,...css},f,h)}
const nota=(s,x=40,y=995,t=CUR.t0+.15)=>{const n=el({left:x,top:y,zIndex:50},'nota',s);TL.fromTo(n,{opacity:0,x:-20},{opacity:1,x:0,duration:.3},t);return n};
const E={pop:'back.out(1.7)',o:'power3.out',io:'power2.inOut'};
function entra(e,t,come='pop',d=.38,s=1){const F={pop:[{opacity:0,scale:.6},{opacity:1,scale:1}],su:[{opacity:0,y:90},{opacity:1,y:0}],giu:[{opacity:0,y:-90},{opacity:1,y:0}],sx:[{opacity:0,x:-140},{opacity:1,x:0}],dx:[{opacity:0,x:140},{opacity:1,x:0}],timbro:[{opacity:0,scale:2.2},{opacity:1,scale:1}],sfuma:[{opacity:0},{opacity:1}]}[come];
  TL.fromTo(e,F[0],{...F[1],duration:come==='timbro'?.2:d,ease:come==='pop'?E.pop:come==='timbro'?'power4.in':E.o},t); if(s) su({timbro:'colpo',sfuma:'niente'}[come]||'pop',t+(come==='timbro'?.16:0)); return e}
// parole che entrano una a una: tt = tempi (uno per parola) oppure istante + passo
function parole(e,t,passo=.09,come='su',s=1){[...e.querySelectorAll(':scope>.w')].forEach((w,i)=>entra(w,Array.isArray(t)?(t[i]??t[t.length-1]+.1*(i-t.length+1)):t+i*passo,come,.3,s&&(Array.isArray(t)||i===0)));return e}
const via=(e,t,to={opacity:0},d=.25)=>TL.to(e,{...to,duration:d,ease:'power2.in'},t);
const muovi=(e,t,to,d=.5,ease=E.io)=>TL.to(e,{...to,duration:d,ease},t);
function conta(e,t,da,aa,d,fmt=n=>Math.round(n).toLocaleString('it-IT'),ease='power2.out'){e.textContent=fmt(da);const o={v:da};TL.fromTo(o,{v:da},{v:aa,duration:d,ease,onUpdate(){e.textContent=fmt(o.v)}},t);return e}
// numero fisso agli istanti dati
function tappe(e,L){L.forEach(([t,s],i)=>TL.set(e,{textContent:s},t))}
function svg(x,y,w,h,vb,body,p){return el({left:x,top:y,width:w,height:h},'',`<svg width="${w}" height="${h}" viewBox="${vb}">${body}</svg>`,p||CUR.el)}
function traccia(path,t,d){const L=path.getTotalLength();path.style.strokeDasharray=L;TL.fromTo(path,{opacity:0},{opacity:1,duration:.01},t);TL.fromTo(path,{strokeDashoffset:L},{strokeDashoffset:0,duration:d,ease:'power2.inOut'},t);su('matita',t,.7)}
window.vai=t=>{for(let i=0;i<SCENE.length;i++){const s=SCENE[i],n=SCENE[i+1];const on=t>=s.t0-.0005&&t<(n&&n.entra!=='taglio'?Math.max(s.t1,n.t0)+.36:s.t1)-.0005;if(on!==s.on){s.el.style.display=on?'block':'none';s.on=on}}TL.seek(t,false)};

// controllo dei margini: scritte fuori da 60 px (destra/sinistra) o 20 px (sopra/sotto)
window.margini=()=>{const o=[];for(const s of SCENE){vai(s.t1-.06);for(const e of s.el.querySelectorAll('.an .w,.fr .w,.nota,.fr')){if(e.matches('.fr')&&e.querySelector('.w'))continue;let v=e,op=1;while(v&&v!==s.el){op*=+getComputedStyle(v).opacity;v=v.parentElement}if(op<.5)continue;const r=e.getBoundingClientRect();if(r.width&&(r.right>1845||r.left<30||r.bottom>1078||r.top<-12))o.push(s.t1.toFixed(1)+' '+e.textContent+' '+[r.left,r.top,r.right,r.bottom].map(Math.round))}}return o};
