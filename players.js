/* Shared by the drummers, singers and bass pages. A page defines, before loading this file:
 D      [name, band, group, x1, x2, x3, light 0-10, text, [approach, url, source] or null, [[deezer id, title, year, youtube id, start second, note]]]
 V      view key -> [score 0-10 from a row, left label, right label]; the Era view is added here
 SHORT  shorter names for tight spots      GR   group key -> label      START  first year, where the songs on the card would mislead
 INF    who they looked up to: [names, url, source, 1 if it comes from a biography and not the player's own words]
 GEAR   [what they play or how the voice is described, url, source, equipboard page]
 PIC    free photos from Wikimedia Commons: [file, author, licence, page, licence url, crop]
 LOOK   the page's own look: one, many, gear, room (space kept clear at the top), keep(w,h) (strips names stay off), draw(w,h), name(i,x,y,box,w,h), play(row,[x,y]) */
const $=s=>document.querySelector(s),B=$('#board'),S=B.querySelector('svg'),K=$('#card'),TOUCH=matchMedia('(hover:none)').matches,phone=()=>innerWidth<=860,still=matchMedia('(prefers-reduced-motion: reduce)').matches;
V.era=[()=>0,'',''];
let view=V[location.hash.slice(1)]?location.hash.slice(1):Object.keys(V)[0],POS=[],cur=-1,pin=false,trk=0,timer,next;
const AT=Object.fromEntries(D.map((d,i)=>[d[0],i])),HERO=D.map(d=>[...new Set((INF[d[0]]||[]).flatMap(x=>x[0]).map(n=>AT[n]).filter(n=>n>=0))]),FAN=D.map((d,i)=>HERO.flatMap((h,j)=>h.includes(i)?[j]:[]));
// eras run left to right. A decade that holds more players gets more room
const FIRST=D.map(d=>START[d[0]]||Math.min(...d[9].map(t=>t[2]))),ERA=(()=>{const L=[['Before 1950',1920,1950],['1950s',1950,1960],['1960s',1960,1970],['1970s',1970,1980],['1980s',1980,1990],['1990s',1990,2000],['2000s',2000,2010],['2010s',2010,2030]].map(e=>[...e,FIRST.filter(y=>y>=e[1]&&y<e[2]).length]).filter(e=>e[3]),W=L.map(e=>3.4+e[3]),all=W.reduce((a,b)=>a+b);let x=0;return L.map((e,i)=>[e[0],e[1],e[2],x/all,(x+=W[i])/all])})();
const eraOf=y=>ERA.find(e=>y<e[2])||ERA.at(-1),eraBox=(y,w)=>{const e=eraOf(y);return[e[3]*w+12,e[4]*w-12]},eraX=(y,w)=>{const e=eraOf(y),[a,b]=eraBox(y,w);return a+(b-a)*(y-e[1])/(e[2]-1-e[1])};
const G=D.map((d,i)=>{const b=document.createElement('button');b.className='g';b.type='button';b.setAttribute('aria-label',d[0]+', '+d[1]);b.innerHTML='<i></i><span></span>';B.append(b);
 b.addEventListener('click',()=>{pin=true;pick(i,true)});
 // hovering plays too, once the visitor has clicked somewhere (browsers block sound before that)
 b.addEventListener('pointerenter',e=>{if(e.pointerType!=='mouse'||cur===i)return;clearTimeout(timer);timer=setTimeout(()=>{pin=false;pick(i,navigator.userActivation?.hasBeenActive)},180)});
 b.addEventListener('pointerleave',()=>clearTimeout(timer));return b});
const KEPT=new Map();let fonts=0;
function layout(){const w=B.clientWidth,h=B.clientHeight,low=phone()||h<900,f0=V[view][0],pl=phone()?16:34,top=LOOK.room||0;
 S.innerHTML=LOOK.draw(w,h);S.setAttribute('viewBox',`0 0 ${w} ${h}`);const strips=LOOK.keep?LOOK.keep(w,h):[];
 // dots sit at their scores, nudged only as far as it takes for every name to have a clear spot
 const hit=(a,b)=>a[0]<b[0]+b[2]&&b[0]<a[0]+a[2]&&a[1]<b[1]+b[3]&&b[1]<a[1]+a[3],out=q=>q[0]<2||q[0]+q[2]>w-4||q[1]<top+2||q[1]+q[3]>h-2||strips.some(s=>hit(q,[0,s[0],w,s[1]-s[0]]));
 const T=G.map((g,i)=>{const t=g.querySelector('span');t.textContent=w<900||w*h<6e5?SHORT[D[i][0]]||D[i][0].split(' ').pop():D[i][0];return t}),Z=T.map(t=>[t.offsetWidth,t.offsetHeight]);
 const place=(gap,seed=7)=>{const P=D.map((d,i)=>[view==='era'?eraX(FIRST[i],w):pl+f0(d)/10*(w-pl*2),h-26-d[6]/10*(h-52-top)]);
  for(let n=0;n<80;n++){for(let a=0;a<P.length;a++)for(let b=0;b<a;b++){const dx=P[a][0]-P[b][0],dy=P[a][1]-P[b][1],q=Math.hypot(dx,dy)||.1;if(q<gap){const m=(gap-q)/2/q;P[a][0]+=dx*m;P[b][0]-=dx*m;P[a][1]+=dy*m;P[b][1]-=dy*m}}
   P.forEach((p,i)=>{const [e0,e1]=view==='era'?eraBox(FIRST[i],w):[14,w-12];p[0]=Math.max(e0,Math.min(e1,p[0]));p[1]=Math.max(top+12,Math.min(h-12,p[1]));for(const [a,b] of strips)if(p[1]>a-10&&p[1]<b+10)p[1]=p[1]<(a+b)/2?a-10:b+10})}
  const dr=low?7:9,R=P.map(p=>[p[0]-dr,p[1]-dr,dr*2,dr*2]),LB=[];let order=P.map((p,i)=>i).sort((a,b)=>P[a][1]-P[b][1]),clash=0,stuck=[];
  for(let pass=0;pass<12;pass++){stuck=[];clash=0;for(const i of order){const [x,y]=P[i],[lw,lh]=Z[i];
    const C=[[13,-lh/2],[-13-lw,-lh/2],[-lw/2,-lh-9],[-lw/2,9],[9,-lh-4],[9,4],[-lw-9,-lh-4],[-lw-9,4],[-lw*.25,-lh-9],[-lw*.75,-lh-9],[-lw*.25,9],[-lw*.75,9]];
    let m=1e9,best;C.forEach((c,ci)=>{const q=[x+c[0],y+c[1],lw,lh];let v=ci*.001+(out(q)?20:0);for(let j=0;j<P.length;j++)if(j!==i){if(hit(q,R[j]))v+=2;if(LB[j]&&hit(q,LB[j]))v++}if(v<m){m=v;best=q}});
    LB[i]=best;if(m>=1){clash++;stuck.push(i)}}
   if(!clash)break;order=[...stuck,...order.filter(i=>!stuck.includes(i))]}
  // still stuck: let clashing names and their neighbours shuffle, keeping the best arrangement seen
  if(clash){let sd=seed;const rnd=()=>(sd=sd*16807%2147483647)/2147483647,N=P.length;
   const opts=P.map(([x,y],i)=>{const [lw,lh]=Z[i],o=[];for(const dy of [-lh/2,-lh-4,4,-lh-9,9,-lh-15,15])for(const dx of [13,-13-lw,9,-lw-9,-lw/2,-lw*.25,-lw*.75]){const q=[x+dx,y+dy,lw,lh];if(out(q)||R.some(d=>hit(q,d)))continue;o.push(q)}return o});
   const bad=(q,i)=>{let c=0;for(let j=0;j<N;j++)if(j!==i&&hit(q,LB[j]))c++;return c};
   // cnt: names each one overlaps; dot: sitting on someone's dot. Only the moved name is recounted
   const cnt=LB.map(bad),dot=LB.map((q,i)=>out(q)||R.some((d,j)=>j!==i&&hit(q,d)));let best=clash=cnt.filter((c,i)=>c||dot[i]).length,keep=LB.slice();
   for(let n=0;n<700&&best;n++){const C=[];for(let i=0;i<N;i++)if(opts[i].length&&(cnt[i]||dot[i]))C.push(i);if(!C.length)break;
    let i=C[rnd()*C.length|0];if(rnd()<.3){const nb=[];for(let j=0;j<N;j++)if(j!==i&&hit(LB[i],LB[j])&&opts[j].length)nb.push(j);if(nb.length)i=nb[rnd()*nb.length|0]}
    let m=1e9,q;for(const o of opts[i]){const v=bad(o,i)+rnd()*(rnd()<.12?2:.5);if(v<m){m=v;q=o}}
    for(let j=0;j<N;j++)if(j!==i)cnt[j]+=hit(q,LB[j])-hit(LB[i],LB[j]);LB[i]=q;cnt[i]=bad(q,i);dot[i]=false;
    let t=0;for(let j=0;j<N;j++)if(cnt[j]||dot[j])t++;if(t<best){best=t;keep=LB.slice()}}
   for(let i=0;i<N;i++)LB[i]=keep[i];clash=best;stuck=[];for(let i=0;i<N;i++){const o=LB.map((q,j)=>j!==i&&hit(q,LB[i])?j:-1).filter(j=>j>=0);if(o.length||!opts[i].length||out(LB[i])||R.some((d,j)=>j!==i&&hit(LB[i],d)))stuck.push(i,...o)}}
  return{P,LB,clash,stuck}};
 const id=[view,w,h,fonts].join(),old=KEPT.get(id);let L=old?.L;if(old)T.forEach((t,i)=>{t.textContent=old.N[i]});
 const began=performance.now(),fit=()=>{L=null;for(let gap=low?15:25;gap<=(low?33:40);gap+=3){const t=place(gap);if(!L||t.clash<L.clash)L=t;if(!L.clash)break}};if(!old)fit();
 // no room for a full name there: use the surname
 for(let n=0;n<4&&!old&&L.clash;n++){let c=0;for(const i of new Set(L.stuck)){const k=SHORT[D[i][0]]||D[i][0].split(' ').pop();if(T[i].textContent!==k){T[i].textContent=k;Z[i]=[T[i].offsetWidth,T[i].offsetHeight];c++}}if(!c)break;fit()}
 for(let n=1;n<5&&!old&&L.clash;n++)for(const gap of low?[15,19,23,29]:[25,31,37]){if(performance.now()-began>300)break;const t=place(gap,n*7919);if(t.clash<L.clash)L=t;if(!L.clash)break}
 KEPT.set(id,{L,N:T.map(t=>t.textContent)});
 // the few names that still have nowhere to go wait for a hover, a search or their group
 const HID=new Set();for(;;){let w0=0,wi=-1;L.LB.forEach((q,i)=>{if(HID.has(i))return;let c=0;L.LB.forEach((o,j)=>{if(j!==i&&!HID.has(j)&&hit(q,o))c+=2});L.P.forEach(([x,y],j)=>{if(j!==i&&hit(q,[x-6,y-6,12,12]))c+=1});if(c&&c>=w0){w0=c;wi=i}});if(wi<0)break;HID.add(wi)}
 G.forEach((g,i)=>g.classList.toggle('hid',HID.has(i)));B.dataset.hid=HID.size;
 POS=L.P;L.P.forEach(([x,y],i)=>{const t=T[i],b=L.LB[i];LOOK.name(i,x,y,b,w,h);t.style.left=b[0]-x+'px';t.style.top=b[1]-y+'px';G[i].style.transform=`translate(${x}px,${y}px)`});
 links()}
// influence lines: from the hero to the player who named them. Era shows them all faintly; picking someone shows theirs
function links(){const I=B.querySelector('.inf'),w=B.clientWidth,h=B.clientHeight,E=$('.end');I.setAttribute('viewBox',`0 0 ${w} ${h}`);
 E.querySelectorAll('b').forEach(b=>b.remove());if(view==='era')for(const e of ERA){const b=document.createElement('b');b.textContent=e[0];b.style.left=(e[3]+e[4])/2*w+'px';E.append(b)}
 const near=cur>=0?new Set([...HERO[cur],...FAN[cur]]):new Set();G.forEach((g,i)=>g.classList.toggle('kin',near.has(i)));
 let s='<defs><marker id="ar" viewBox="0 0 8 8" refX="6" refY="4" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L8 4L0 8Z" style="fill:var(--paper);stroke:var(--ink);stroke-width:.8"/></marker></defs>';
 HERO.forEach((H,j)=>H.forEach(i=>{const mine=cur>=0&&(i===cur||j===cur);if(!mine&&(view!=='era'||near.size))return;
  const [ax,ay]=POS[i],[bx,by]=POS[j],q=Math.hypot(bx-ax,by-ay)||1,k=Math.min(70,q*.18)*(bx<ax?1:-1),mx=(ax+bx)/2-(by-ay)/q*k,my=(ay+by)/2+(bx-ax)/q*k,c=Math.hypot(bx-mx,by-my)||1,p=`M${ax.toFixed(1)} ${ay.toFixed(1)}Q${mx.toFixed(1)} ${my.toFixed(1)} ${(bx-(bx-mx)/c*11).toFixed(1)} ${(by-(by-my)/c*11).toFixed(1)}`;
  s+=!mine?`<path class="all" d="${p}" style="stroke:${LOOK.line||'var(--mid)'}"/>`:`<g class="mine"><path d="${p}" style="stroke:var(--ink)"/><path d="${p}" style="stroke:var(--paper)" pathLength="1" marker-end="url(#ar)"/></g>`}));I.innerHTML=s}
function setView(v){view=v;$('#lo').textContent=V[v][1];$('#hi').textContent=V[v][2];$('.end').classList.toggle('dec',v==='era');if(cur<0)card();document.querySelectorAll('.views button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===v));layout()}
// each hero carries its source as a tooltip; the folded notes list the sources, their own words before biographies
const who=a=>a.map(i=>typeof i==='string'?i:`<button type="button" data-g="${i}">${D[i][0]}</button>`).join(', ');
const heroes=n=>(INF[n]||[]).slice().sort((a,b)=>(a[3]||0)-(b[3]||0)).flatMap(x=>x[0].map(h=>`<span title="${x[3]?'Biography':'Their own words'}: ${x[2]}">${who([AT[h]??h])}</span>`));
// long lists stop early and open on a click; shorter windows stop sooner
const some=(a,k)=>{const n=innerHeight>960?5:innerHeight>820?4:3;return a.length>n+1?`${a.slice(0,n).join(', ')} and <button type="button" data-all="${k}">${a.length-n} more</button>`:a.join(', ')};
const out=(h,t)=>`<a href="${h}" target="_blank" rel="noopener">${t}</a>`,row=(k,v)=>v?`<div><dt>${k}</dt><dd>${v}</dd></div>`:'';
const face=n=>{const p=PIC[n];return p?`<a class="face" href="${p[3]}" target="_blank" rel="noopener" title="Photo: ${p[1]}, ${p[2]}"><img src="faces/${p[0]}.webp" alt="" style="object-position:${p[5]}"></a>`:''};
const gear=n=>{const [g,,,e]=GEAR[n]||[];return g?`<b>${g}</b>${e?' · '+out('https://equipboard.com/pros/'+e,'Equipboard'):''}`:''};
const fine=d=>{const n=d[0],[g,u,s]=GEAR[n]||[],L=INF[n]||[],p=PIC[n],src=b=>[...new Set(L.filter(x=>!!x[3]===b).map(x=>out(x[1],x[2])))].join(', '),own=src(false),bio=src(true);
 return `<details class="fine"><summary>Sources${p?' and photo credit':''}</summary>${g?`<p>${LOOK.gear}: ${out(u,s)}</p>`:''}${own?`<p>Heroes, in their own words: ${own}</p>`:''}${bio?`<p>Heroes, from biographies: ${bio}</p>`:''}${d[8]?`<p>Approach: ${out(d[8][1],d[8][2])}</p>`:''}<p>Position on the chart: our ear</p>${p?`<p>Photo: ${out(p[3],p[1])}, ${p[4]?out(p[4],p[2]):p[2]}</p>`:''}</details>`};
function pick(i,play){cur=i;trk=Math.max(0,D[i][9].findIndex(t=>t[3]));G.forEach((g,j)=>g.classList.toggle('on',j===i));LOOK.play(D[i],POS[i]);links();card(play);K.classList.add('up')}
function card(play){clearTimeout(next);if(cur<0){K.innerHTML=`<h2>Pick a ${LOOK.one}</h2><p>Click a name to hear 30 seconds of them. After that, hovering plays them too.</p>`+(view==='era'?`<p>Each line runs from a hero to a ${LOOK.one} who looked up to them, in their own words or a biographer’s.</p>`:'');return}
 const d=D[cur],T=d[9],H=heroes(d[0]),F=FAN[cur].map(i=>who([i])),facts=row(LOOK.gear,gear(d[0]))+row('Heroes',some(H,'H'))+row('Fans',some(F,'F'))+row('Approach',d[8]&&d[8][0]).replace('<div>','<div class="way">');
 K.innerHTML=`<button id="shut" type="button" aria-label="Close">×</button><div class="top"><div><h2>${d[0]}</h2><p class="band">${d[1]}</p><p>${d[7]}</p></div>${face(d[0])}</div>${facts?`<dl class="facts">${facts}</dl>`:''}${fine(d)}<div class="pl"></div><ul class="tr">${T.map((t,j)=>`<li><button type="button" title="${(t[1]+(t[5]?`, ${t[5]}`:'')).replace(/"/g,'&quot;')}" data-j="${j}" aria-current="${j===trk}"><span>${t[1]}${t[3]?`<em>${t[5]||'video'}</em>`:''}</span><small>${t[2]}</small></button></li>`).join('')}</ul>`;
 $('#shut').onclick=()=>{cur=-1;big=false;K.classList.remove('big','up');G.forEach(g=>g.classList.remove('on'));links();setTimeout(()=>cur<0&&card(),300)};
 K.querySelectorAll('.tr button').forEach(b=>b.onclick=()=>{trk=+b.dataset.j;pin=true;card(true)});
 K.querySelectorAll('[data-all]').forEach(b=>b.onclick=()=>{const p=b.parentNode;p.innerHTML=(b.dataset.all==='H'?H:F).join(', ');kin(p)});
 const kin=e=>e.querySelectorAll('[data-g]').forEach(b=>b.onclick=()=>{pin=true;pick(+b.dataset.g,true)});kin(K);
 const box=K.querySelector('.pl');
 if(!play){const b=document.createElement('button');b.className='play';b.type='button';b.textContent='Play 30 seconds';b.onclick=()=>card(true);box.append(b);return}
 const f=document.createElement('iframe'),t=T[trk],on=()=>{if(trk<T.length-1){trk++;card(true)}};f.allow='autoplay; encrypted-media; clipboard-write; fullscreen';
 // YouTube first. If the video will not play here, Deezer takes over
 if(t[3]&&!NOYT.has(t[3])){f.className='yt';f.title=t[1]+' on YouTube';f.referrerPolicy='strict-origin-when-cross-origin';f.src=`https://www.youtube-nocookie.com/embed/${t[3]}?autoplay=${TOUCH?0:1}&start=${t[4]}&end=${t[4]+30}&playsinline=1&rel=0&enablejsapi=1&origin=${encodeURIComponent(location.origin)}`;
  f.onload=()=>f.contentWindow?.postMessage('{"event":"listening","id":1}','*');YT={f,v:t[3],began:false,on};box.append(f);const z=document.createElement('button');z.type='button';z.className='size';z.onclick=()=>setBig(!big);box.append(z);setBig(big);return}
 K.classList.remove('big');
 // Deezer's own player; phones need one tap on it, because they will not start sound inside another site's frame
 f.title=t[1]+' on Deezer';f.src=`https://widget.deezer.com/widget/light/track/${t[0]}?tracklist=false&autoplay=${TOUCH?0:1}&radius=false`;box.append(f);
 if(!TOUCH)next=setTimeout(on,31500)}
// the video can grow to cover the chart. The frame itself never moves in the page, so it keeps playing
let big=false;function setBig(v){big=v;const z=K.querySelector('.size'),p=K.querySelector('.pl');K.classList.toggle('big',v&&!!z);if(!z)return;z.textContent=v?'Smaller video':'Larger video';
 const r=B.getBoundingClientRect(),w=Math.min(r.width-40,(r.height-84)*16/9);p.style.cssText=v?`left:${r.left}px;top:${r.top}px;width:${r.width}px;height:${r.height}px;--vw:${w}px;--vh:${w*9/16}px`:'';p.onclick=v?e=>{if(e.target===p)setBig(false)}:null}
addEventListener('keydown',e=>{if(e.key==='Escape'&&big)setBig(false)});addEventListener('resize',()=>big&&setBig(true));
const NOYT=new Set();let YT=null;
addEventListener('message',e=>{if(!YT||!YT.f.isConnected||e.source!==YT.f.contentWindow||e.origin!=='https://www.youtube-nocookie.com')return;let m;try{m=JSON.parse(e.data)}catch{return}
 const st=m.event==='onStateChange'?m.info:m.info?.playerState;if(m.event==='onError'){NOYT.add(YT.v);card(true)}else if(st===1)YT.began=true;else if(st===0&&YT.began){const go=YT.on;YT=null;if(!TOUCH)go()}});
document.querySelectorAll('.views button').forEach(b=>b.addEventListener('click',()=>{setBig(false);history.replaceState(null,'','#'+b.dataset.v);setView(b.dataset.v)}));
// the key doubles as a filter
const KEY=$('.key');let only=null;for(const [k,t] of Object.entries(GR)){const b=document.createElement('button');b.type='button';b.textContent=t;b.setAttribute('aria-pressed','false');b.onclick=()=>{only=only===k?null:k;Q.value='';paint()};KEY.append(b)}
const Q=$('#q'),fold=t=>t.replace(/ø/gi,'o').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[’'.]/g,'').replace(/[^a-z0-9]+/g,' ').trim();
const WORDS=D.map(d=>[fold(d[0]),fold(d[1]),...d[9].map(t=>fold(t[1]))]);let found=[],at=-1;
// names first, then bands, then songs; every match starts at the start of a word
function look(){const q=fold(Q.value);at=-1;if(!q)return found=[];const s=WORDS.map((w,i)=>[i,w.findIndex(t=>t.split(' ').some((_,k,a)=>a.slice(k).join('').startsWith(q.replace(/ /g,''))))]).filter(m=>m[1]>=0);return found=s.sort((a,b)=>Math.min(a[1],2)-Math.min(b[1],2)||a[0]-b[0])}
function paint(){look();const q=!!Q.value.trim(),hit=new Set(found.map(m=>m[0]));if(q)only=null;KEY.querySelectorAll('button').forEach((x,i)=>x.setAttribute('aria-pressed',Object.keys(GR)[i]===only));
 G.forEach((g,i)=>{const on=q?hit.has(i):D[i][2]===only;g.classList.toggle('lit',on);g.classList.toggle('off',(q||only!==null)&&!on)});$('#qn').textContent=q?found.length?found.length+' found':'Not here yet':'';$('#qx').hidden=!Q.value}
function step(n){if(!found.length)return;at=at<0?(n>0?0:found.length-1):(at+n+found.length)%found.length;const [i,k]=found[at];pin=true;pick(i,true);if(k>1){trk=k-2;card(true)}}
Q.addEventListener('input',paint);Q.addEventListener('keydown',e=>{if(e.isComposing)return;if(e.key==='Enter'||e.key==='ArrowDown'){e.preventDefault();step(1)}else if(e.key==='ArrowUp'){e.preventDefault();step(-1)}else if(e.key==='Escape'){Q.value='';paint()}});
$('#qx').onclick=()=>{Q.value='';paint();Q.focus()};addEventListener('keydown',e=>{if(e.key==='/'&&!e.metaKey&&!e.ctrlKey&&document.activeElement!==Q){e.preventDefault();Q.focus()}});
let rs;addEventListener('resize',()=>{clearTimeout(rs);rs=setTimeout(layout,80)});card();setView(view);document.fonts.ready.then(()=>{fonts=1;layout()});
requestAnimationFrame(()=>requestAnimationFrame(()=>B.classList.add('go')));
// arriving from the menu's search: ?who=jimi-hendrix opens that person
{const who=new URLSearchParams(location.search).get('who'),ws=n=>n.replace(/ø/gi,'o').normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[’'`ʻ]/g,'').replace(/&/g,' and ').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
 if(who){const i=D.findIndex(d=>ws(d[0])===who),open=()=>{pin=true;pick(i,false)};if(i>=0){if(document.readyState==='complete')open();else addEventListener('load',open)}}}
