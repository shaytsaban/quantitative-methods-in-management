/* ---------- lesson 3 on: autofit (Shay, 2026-12-03: "use the real estate of the slides"; the 432348 kit, 2026-11-24). The body of a
   content slide is scaled up, at most MAX times, until it reaches the footer. It is measured with every reveal shown, every staged
   solution, fix and explanation open, and room for a three line feedback bar, so nothing overflows later. No zoom that makes a
   table cell clip its content. All slides are fitted at load, and again once every font face is in. ---------- */
(function(){
 const MAX=1.75;
 function fitOne(s){const w=s.querySelector(':scope > .afit');if(!w)return;
  const cs=getComputedStyle(s),cw=s.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight);
  let cur=1;const lim=()=>720-37-2-14*cur,top=()=>s.getBoundingClientRect().top;
  const k0=(s.getBoundingClientRect().height/720)||1;
  const bottom=()=>(w.getBoundingClientRect().bottom-top())/k0;
  const set=z=>{cur=z;w.style.zoom=z;w.style.width=(cw/z)+'px';};
  const cells=[...w.querySelectorAll('td,th,.eq,.trow,.xyb,.tq,.tmap,.tsol')],clipped=()=>cells.some(c=>c.offsetParent&&c.scrollWidth>c.clientWidth+1);
  const ok=()=>bottom()<=lim()&&!clipped();   /* a hidden step sits 14px (times the zoom) lower until revealed */
  /* a solved "find the mistake" hides the lines after the wrong one and shows the fix: measure it that way */
  const aft=[];s.querySelectorAll('.act.err').forEach(b=>{const bad=+b.dataset.bad;b.querySelectorAll('.el').forEach((l,i)=>{if(i>bad){l.classList.add('afm-after');aft.push(l);}});});
  /* every feedback bar is measured holding the longest message it can show: the solved "find the mistake", a trap, a hint, a row's reason */
  const fbs=[...s.querySelectorAll('.fbbar')].map(fb=>{const h=fb.closest('.act')||fb.parentElement,c=[fb.innerHTML];
   if(h.matches('.err'))c.push('<b>נכון, כאן הטעות.</b> '+h.dataset.w);
   try{JSON.parse(h.dataset.traps||'[]').forEach(t=>c.push('<b>עדיין לא.</b> '+t[1]));}catch(e){}
   h.querySelectorAll('.hints>div').forEach(d=>c.push('<b>רמז 1:</b> '+d.innerHTML));
   h.querySelectorAll('.srow,.el').forEach(r=>{if(r.dataset.w)c.push('<b>השורה הזו נכונה.</b> '+r.dataset.w+' המשיכו לחפש בשורות שאחריה.');});
   const keep=fb.innerHTML,cls=fb.className;fb.innerHTML=c.reduce((x,y)=>y.replace(/<[^>]+>/g,'').length>x.replace(/<[^>]+>/g,'').length?y:x);return [fb,keep,cls];});
  const hid=[...s.querySelectorAll('.st:not(.show)')];hid.forEach(e=>e.classList.add('show'));s.classList.add('afm');set(1);
  /* one exercise on its slide: the question decides the zoom; the staged solution is measured short, then fills down to the footer and scrolls inside */
  const tb=[...w.querySelectorAll('.try.big .tsol')];tb.forEach(t=>{t.style.maxHeight='300px';});
  if(ok()){let lo=1,hi=MAX,byClip=false;for(let i=0;i<11;i++){const m=(lo+hi)/2;set(m);if(ok())lo=m;else{hi=m;byClip=bottom()<=lim();}}set(byClip?Math.max(1,lo*.97):lo);}
  else set(1);
  tb.forEach(t=>{const y=(t.getBoundingClientRect().top-top())/k0;t.style.maxHeight=Math.max(300,(lim()-y)/cur)+'px';});
  s.classList.remove('afm');hid.forEach(e=>e.classList.remove('show'));aft.forEach(l=>l.classList.remove('afm-after'));fbs.forEach(([fb,h,c])=>{fb.innerHTML=h;fb.className=c;});}
 const all=()=>document.querySelectorAll('.slide').forEach(fitOne);
 all();addEventListener('load',()=>{all();setTimeout(all,600);});if(document.fonts&&document.fonts.ready)document.fonts.ready.then(all);
 if(document.fonts){Promise.all([...document.fonts].map(f=>f.load().catch(()=>{}))).then(all);document.fonts.addEventListener('loadingdone',all);}
 window.__autofit=all;
})();
