(()=>{
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
/* intro */
const boot=$('.boot');
if(boot){
  let seen=false;try{seen=sessionStorage.getItem('mcc-boot')}catch(e){}
  if(RM||seen){boot.remove()}else{
    try{sessionStorage.setItem('mcc-boot','1')}catch(e){}
    boot.hidden=false;
    let done=false;const end=()=>{if(done)return;done=true;boot.classList.add('out');setTimeout(()=>boot.remove(),420);removeEventListener('keydown',end);};
    boot.addEventListener('click',end);addEventListener('keydown',end);setTimeout(end,2300);
  }
}
/* header + scroll meters */
const hdr=$('.hdr'),depth=$('.depth'),dm=$('.d-mark b'),mbar=$('.mbar');
const onScroll=()=>{
  const y=scrollY,h=document.documentElement.scrollHeight-innerHeight,p=h>0?Math.min(1,y/h):0;
  document.documentElement.style.setProperty('--sp',p.toFixed(4));
  hdr&&hdr.classList.toggle('scrolled',y>10);
  if(depth){depth.classList.toggle('show',y>200);dm.textContent=(p*6).toFixed(1)}
  mbar&&mbar.classList.toggle('show',y>420);
};
addEventListener('scroll',onScroll,{passive:true});onScroll();
/* menus */
const bg=$('.burger'),mn=$('#mnav');
bg&&bg.addEventListener('click',()=>{const o=bg.getAttribute('aria-expanded')==='true';bg.setAttribute('aria-expanded',!o);mn.hidden=o;bg.setAttribute('aria-label',o?'Open menu':'Close menu')});
$$('.acc').forEach(b=>b.addEventListener('click',()=>{const o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',!o);b.nextElementSibling.hidden=o}));
$$('.dd-btn').forEach(b=>b.addEventListener('click',e=>{e.stopPropagation();const d=b.parentElement,o=d.classList.toggle('open');b.setAttribute('aria-expanded',o)}));
document.addEventListener('click',()=>$$('.dd.open').forEach(d=>{d.classList.remove('open');$('.dd-btn',d).setAttribute('aria-expanded','false')}));
addEventListener('keydown',e=>{if(e.key==='Escape')$$('.dd.open').forEach(d=>d.classList.remove('open'))});
/* demo pill */
const demo=$('.demo');demo&&$('button',demo).addEventListener('click',()=>demo.remove());
/* reveal */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);if(e.target.classList.contains('meter'))roll(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('[data-r],.cta').forEach(el=>RM?el.classList.add('in'):io.observe(el));
/* hour meters */
function roll(m){$$('.dg',m).forEach((d,k)=>{const c=$('.dcol',d);c.style.setProperty('--k',k);c.style.setProperty('--n',d.dataset.v)})}
if(RM)$$('.meter').forEach(roll);
$$('.meter').forEach(m=>{if(!RM&&m.getBoundingClientRect().top<innerHeight)setTimeout(()=>roll(m),300)});
/* trench progress */
$$('.dig-s').forEach(sec=>{
  const steps=$$('.dstep',sec),tr=$('.trench',sec);
  const upd=()=>{const r=sec.getBoundingClientRect();let q=(innerHeight*.85-r.top)/(r.height*.8);q=Math.max(0,Math.min(1,q));if(RM)q=1;tr.style.setProperty('--q',q.toFixed(3));steps.forEach((s,i)=>{if(q>=(i+.4)/steps.length)s.classList.add('on')})};
  addEventListener('scroll',upd,{passive:true});upd();
});
/* signature prop */
const prop=$('.prop');
if(prop){
  const sl=$$('.slide',prop),dots=$$('.pdot',prop),lab=$('.tlab',prop),wipe=$('.wipe',prop);let i=0,t=null,busy=false,vis=true;
  const show=n=>{if(busy||n===i)return;n=(n+sl.length)%sl.length;const im=$('img',sl[n]);im.loading='eager';
    const swap=()=>{sl[i].classList.remove('on');dots[i].classList.remove('on');i=n;sl[i].classList.add('on');dots[i].classList.add('on');lab.textContent=sl[i].dataset.l};
    if(RM){swap();return}busy=true;wipe.classList.remove('go');void wipe.offsetWidth;wipe.classList.add('go');setTimeout(swap,300);setTimeout(()=>busy=false,640)};
  $('.next',prop).addEventListener('click',()=>{show(i+1);restart()});$('.prev',prop).addEventListener('click',()=>{show(i-1);restart()});
  dots.forEach((d,k)=>d.addEventListener('click',()=>{show(k);restart()}));
  const restart=()=>{clearInterval(t);if(!RM)t=setInterval(()=>{if(vis&&!document.hidden&&!prop.matches(':hover,:focus-within'))show(i+1)},5200)};
  new IntersectionObserver(es=>vis=es[0].isIntersecting).observe(prop);
  addEventListener('load',()=>setTimeout(()=>sl.forEach(s=>$('img',s).loading='eager'),1200));
  restart();
}
/* before/after */
$$('.ba').forEach(b=>$$('.ba-t button',b).forEach(btn=>btn.addEventListener('click',()=>{const a=btn.dataset.ba==='a';b.classList.toggle('show',a);$$('.ba-t button',b).forEach(x=>x.setAttribute('aria-pressed',x===btn))})));
/* decoder tabs */
$$('[role=tablist].lt').forEach(tl=>{
  const tabs=$$('[role=tab]',tl),wrap=tl.closest('.dec-g'),spray=$('.spray',wrap);
  const sel=t=>{tabs.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;$('#'+x.getAttribute('aria-controls')).hidden=!on});spray.style.setProperty('--cur',getComputedStyle(t).getPropertyValue('--lc'))};
  tabs.forEach((t,k)=>{t.addEventListener('click',()=>sel(t));t.addEventListener('keydown',e=>{let n=null;if(e.key==='ArrowRight'||e.key==='ArrowDown')n=(k+1)%tabs.length;if(e.key==='ArrowLeft'||e.key==='ArrowUp')n=(k-1+tabs.length)%tabs.length;if(e.key==='Home')n=0;if(e.key==='End')n=tabs.length-1;if(n!==null){e.preventDefault();tabs[n].focus();sel(tabs[n])}})});
  sel(tabs[0]);
});
/* gallery filter + lightbox */
const fch=$$('.fchip');fch.forEach(c=>c.addEventListener('click',()=>{fch.forEach(x=>x.setAttribute('aria-pressed',x===c));const f=c.dataset.f;$$('.gi').forEach(g=>g.hidden=!(f==='all'||g.dataset.c===f))}));
const lb=$('.tlb');
if(lb){let list=[],k=0,last=null;const li=$('img',lb),lc=$('figcaption',lb);
  const open=n=>{k=(n+list.length)%list.length;const im=$('img',list[k]);li.src=im.currentSrc||im.src;li.alt=im.alt;lc.textContent=im.alt};
  $$('.gi-b').forEach(b=>b.addEventListener('click',()=>{list=$$('.gi:not([hidden])');last=b;lb.hidden=false;open(list.indexOf(b.closest('.gi')));$('.tlb-x',lb).focus()}));
  const close=()=>{lb.hidden=true;li.removeAttribute('src');last&&last.focus()};
  $('.tlb-x',lb).addEventListener('click',close);$('.tlb-p',lb).addEventListener('click',()=>open(k-1));$('.tlb-n',lb).addEventListener('click',()=>open(k+1));
  lb.addEventListener('click',e=>{if(e.target===lb)close()});
  addEventListener('keydown',e=>{if(lb.hidden)return;if(e.key==='Escape')close();if(e.key==='ArrowRight')open(k+1);if(e.key==='ArrowLeft')open(k-1);if(e.key==='Tab'){const f=$$('button',lb);const a=f.indexOf(document.activeElement);e.preventDefault();f[(a+(e.shiftKey?-1:1)+f.length)%f.length].focus()}});
  let sx=0;lb.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});lb.addEventListener('touchend',e=>{const d=e.changedTouches[0].clientX-sx;if(Math.abs(d)>40)open(k+(d<0?1:-1))});
}
/* planner */
const pf=$('#planner');
if(pf){
  const TR=['Utility Trenching','Water & Sewer Line Trenching','Drainage Solutions'];
  const run=$('#run',pf),ro=$('.run-o',pf),rb=$('.run-bar',pf),pr=$('.pl-run',pf),pt=$('.pt-l',pf);
  const q=new URLSearchParams(location.search).get('service');if(q){const o=[...pf.svc.options].find(o=>o.value.toLowerCase().startsWith(q.toLowerCase()));if(o)pf.svc.value=o.value}
  const val=()=>{const type=pf.querySelector('[name=type]:checked').value,svc=pf.svc.value,isT=TR.includes(svc),r=+run.value;
    pr.classList.toggle('off',!isT);run.disabled=!isT;ro.textContent=r?`About ${r} ft`:'Not sure yet';rb.style.setProperty('--r',r/500);
    pt.textContent=`${type} · ${svc} · ${pf.loc.value}${isT&&r?` · ~${r} ft run`:''}`;return{type,svc,isT,r}};
  pf.addEventListener('input',val);pf.addEventListener('change',val);val();
  pf.addEventListener('submit',e=>{e.preventDefault();const v=val();
    if(!pf.fn.value.trim()||!pf.ph.value.trim()){(pf.fn.value.trim()?pf.ph:pf.fn).focus();pf.fn.reportValidity&&(!pf.fn.value.trim()?pf.fn:pf.ph).reportValidity();return}
    const lines=[`Project type: ${v.type}`,`Service needed: ${v.svc}`,`Project location: ${pf.loc.value}`];
    if(v.isT)lines.push(`Approximate trench run: ${v.r?v.r+' ft':'Not sure yet'}`);
    lines.push(`Name: ${pf.fn.value} ${pf.ln.value}`.trim(),`Phone: ${pf.ph.value}`);if(pf.em.value)lines.push(`Email: ${pf.em.value}`);if(pf.co.value)lines.push(`Company: ${pf.co.value}`);
    lines.push('',`Project details:`,pf.msg.value||'(none yet)');
    const href=`mailto:McCutcheonServicesLLC@gmail.com?subject=${encodeURIComponent('Quote request: '+v.svc+' in '+pf.loc.value)}&body=${encodeURIComponent(lines.join('\n'))}`;
    pf._last=href;location.href=href});
}
/* 811 easter egg */
let buf='';addEventListener('keydown',e=>{if(e.target.matches('input,textarea,select'))return;buf=(buf+e.key).slice(-3);if(buf==='811'){buf='';
  const b=document.createElement('div');b.className='egg';b.setAttribute('role','status');b.textContent='Called before you dug \u2713 Lines marked. Dig safe!';document.body.appendChild(b);
  if(!RM){for(let n=0;n<26;n++){const c=document.createElement('i');c.className='clod';const x=innerWidth/2,y=innerHeight*.4;c.style.left=x+'px';c.style.top=y+'px';document.body.appendChild(c);
    const a=Math.random()*Math.PI*2,d=120+Math.random()*220;c.animate([{transform:'translate(0,0)'},{transform:`translate(${Math.cos(a)*d}px,${Math.sin(a)*d+200}px) rotate(${Math.random()*360}deg)`,opacity:0}],{duration:1400+Math.random()*600,easing:'cubic-bezier(.2,.6,.4,1)',fill:'forwards'});setTimeout(()=>c.remove(),2200)}}
  setTimeout(()=>b.remove(),4000)}});
})();
