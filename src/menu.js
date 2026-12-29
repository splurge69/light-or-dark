/* pick a mood: six well-known styles at that point on the scale, six more on request */
{const M=__M__,mp=document.getElementById('mp'),ms=[...document.querySelectorAll('.md')],at={};let on=-1;
const sty=n=>{for(const e of IX){const s=e[3].find(x=>x[0]===n);if(s)return[e,s]}};
const show=()=>{const l=M[on].s,o=at[on]||0,hs=el('div','hits'),hd=el('p','hd'),t=el('span');t.append(el('b',null,M[on].n),' sounds like this. Tap one to hear it.');hd.append(t);
  if(l.length>6){const b=el('button','mo','Show me others');b.type='button';b.onclick=()=>{at[on]=(o+6)%l.length;show()};hd.append(b)}
  for(let k=0;k<Math.min(6,l.length);k++){const[e,s]=sty(l[(o+k)%l.length]);hs.append(tile(e[0],s,s[4].slice(0,2).join(', '),null))}
  mp.textContent='';mp.append(hd,hs);mp.hidden=false;sync();const b=mp.getBoundingClientRect();if(b.bottom>innerHeight)scrollBy({top:Math.min(b.bottom-innerHeight+24,document.querySelector('.moods').getBoundingClientRect().top-16),behavior:'smooth'})};
ms.forEach((b,i)=>b.addEventListener('click',()=>{on=on===i?-1:i;ms.forEach((x,k)=>x.setAttribute('aria-pressed',k===on));if(on<0){mp.hidden=true;return}if(q.value){q.value='';draw()}show()}));
q.addEventListener('input',()=>{if(on>=0&&q.value.trim()){on=-1;ms.forEach(x=>x.setAttribute('aria-pressed',false));mp.hidden=true}});
document.querySelectorAll('.try button').forEach(b=>b.addEventListener('click',()=>{q.value=b.textContent;q.dispatchEvent(new Event('input',{bubbles:true}))}));
/* browse: one set at a time, and the address remembers it so Back works */
const G=[...document.querySelectorAll('#all .grp')],gts=document.querySelector('.gts'),inn=document.querySelector('.in'),tabs=[...document.querySelectorAll('.tabs a')];
const view=jump=>{all.classList.add('ready');let h=location.hash.slice(1);if(h==='players')h='instruments';const g=G.find(x=>x.id===h),ev=h==='all-guides',own=g&&(h==='instruments'||h==='charts');
  gts.hidden=!!(g||ev);inn.hidden=!(ev||g&&!own);G.forEach(x=>x.hidden=!(x===g||ev&&x.id!=='instruments'&&x.id!=='charts'));all.classList.toggle('every',ev);
  tabs.forEach(a=>{const k=a.hash.slice(1);(k===(own?h:'genres'))?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current')});
  if(jump){const r=document.querySelector('.br').getBoundingClientRect();if(r.top<0||r.top>innerHeight*.55)scrollTo({top:r.top+scrollY-20})}};
G.forEach(x=>x.dataset.id=x.id);addEventListener('hashchange',()=>view(true));view(false);
/* the groups are shown here, not scrolled to */
document.addEventListener('click',e=>{const a=e.target.closest('#all a[href^="#"]');if(!a||e.metaKey||e.ctrlKey)return;e.preventDefault();history.pushState(null,'',location.pathname+a.hash);view(true)});addEventListener('popstate',()=>view(false));sync()}
