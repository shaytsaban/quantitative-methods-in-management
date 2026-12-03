/* ---------- lesson 3 on: a graph enlarged to the whole screen, built step by step (Shay, 2026-12-03: "click the graph and get a
   step by step animation of the graph, huge, with its intersections with the axes and the equation of the line on it").
   Every group of a plane carries data-z (its step) and data-zc (its caption). Groups marked .zo (axis intercepts, the large
   equation) appear only here; .so (the small slide labels) only on the slide. Keys: next = Left / Space / Enter, back = Right,
   Escape closes. ---------- */
(function(){
 const ov=document.createElement('div');ov.id='gzov';ov.className='gzov';ov.setAttribute('dir','rtl');
 ov.innerHTML='<div class="gz-box"><div class="gz-top"><b class="gz-t"></b><button class="gz-x" type="button">סגירה ✕</button></div>'
  +'<div class="gz-svg"></div><div class="gz-bar"><button class="gz-prev" type="button">→ הקודם</button><div class="gz-cap"></div>'
  +'<span class="gz-k"></span><button class="gz-all" type="button">הכול</button><button class="gz-next" type="button">הבא ←</button></div></div>';
 document.body.appendChild(ov);
 const box=ov.querySelector('.gz-svg'),cap=ov.querySelector('.gz-cap'),kk=ov.querySelector('.gz-k');let steps=[],k=0;
 const START='הצירים. לחצו ״הבא״, והגרף ייבנה שלב אחר שלב.';
 /* a line is drawn with the Web Animations API: a CSS transition of stroke-dashoffset can stall on an SVG line (seen 2026-12-03) */
 let last=0;
 function render(){steps.forEach((grp,i)=>grp.forEach(e=>{const on=i<k;e.classList.toggle('gz-on',on);
   e.querySelectorAll('line[pathLength]').forEach(l=>{l.style.strokeDashoffset=on?'0':'1';if(on&&i===k-1&&k===last+1&&l.animate)l.animate([{strokeDashoffset:1},{strokeDashoffset:0}],{duration:1100,easing:'ease-out'});});}));
  last=k;
  cap.innerHTML=k?(steps[k-1].map(e=>e.dataset.zc).find(Boolean)||''):START;kk.textContent='שלב '+k+' מתוך '+steps.length;
  ov.querySelector('.gz-prev').disabled=k===0;ov.querySelector('.gz-next').disabled=k===steps.length;}
 function open(plane){const svg=plane.querySelector('svg').cloneNode(true);
  svg.querySelectorAll('*').forEach(e=>{if(e.classList){[...e.classList].forEach(c=>{if(c==='st'||c==='show'||c.startsWith('an-'))e.classList.remove(c);});}e.removeAttribute('data-n');});
  svg.classList.add('gz');box.innerHTML='';box.appendChild(svg);
  const by={};svg.querySelectorAll('[data-z]').forEach(e=>{(by[e.dataset.z]=by[e.dataset.z]||[]).push(e);});
  steps=Object.keys(by).map(Number).sort((a,b)=>a-b).map(z=>by[z]);k=0;last=0;
  const s=plane.closest('.slide'),h=s&&s.querySelector('h2');ov.querySelector('.gz-t').textContent=h?h.textContent:'';
  ov.classList.add('open');render();}
 function close(){ov.classList.remove('open');box.innerHTML='';}
 const next=()=>{if(k<steps.length){k++;render();}},prev=()=>{if(k>0){k--;render();}};
 ov.querySelector('.gz-next').addEventListener('click',next);ov.querySelector('.gz-prev').addEventListener('click',prev);
 ov.querySelector('.gz-all').addEventListener('click',()=>{k=steps.length;render();});
 ov.querySelector('.gz-x').addEventListener('click',close);
 box.addEventListener('click',next);ov.addEventListener('click',e=>{if(e.target===ov)close();});
 /* a click on a plane opens it, before the deck reads the click as "next slide step" */
 document.addEventListener('click',e=>{const p=e.target.closest&&e.target.closest('.slide .plane');if(!p)return;e.stopPropagation();e.preventDefault();open(p);},true);
 addEventListener('keydown',e=>{if(!ov.classList.contains('open'))return;e.stopImmediatePropagation();
  if(e.key==='ArrowLeft'||e.key===' '||e.key==='Enter'||e.key==='PageDown'){e.preventDefault();next();}
  else if(e.key==='ArrowRight'||e.key==='PageUp'||e.key==='Backspace'){e.preventDefault();prev();}
  else if(e.key==='Escape'){e.preventDefault();close();}},true);
 window.__gzoom={open,next,prev,close,state:()=>({k,n:steps.length,open:ov.classList.contains('open')})};
})();
