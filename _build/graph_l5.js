/* ===== meeting 5 on: the parabola. PICKQ: find points on the plane by clicking, then the curve is drawn through them.
   PLAB: change a and c in y = a·x² + c, and watch the parabola. The helpers come from graph_l4.js (window.__gx4). ===== */
(function(){
const {$,$$,E,M,V,P,scale,live,inside,txt,dot,line,say,nf,NAVY,CORAL,RED,GREY,GREEN}=window.__gx4;
const PURP='#4f33c9';
const f=(F,x)=>F.a*x*x+F.b*x+F.c;
/* a parabola is exactly one quadratic Bezier curve: clipped to the plane */
function curve(p,s,a,b,c,col,o){o=o||{};if(!a)return b===0?line(p,s,0,c,col,o):line(p,s,b,c,col,o);
 const far=a>0?s.y1:s.y0,d=b*b-4*a*(c-far);if(d<=0)return null;const r=[(-b-Math.sqrt(d))/(2*a),(-b+Math.sqrt(d))/(2*a)].sort((x,y)=>x-y),xa=Math.max(s.x0,r[0]),xb=Math.min(s.x1,r[1]);if(xa>=xb)return null;
 const g=x=>a*x*x+b*x+c,ya=g(xa),yb=g(xb),yc=ya+(2*a*xa+b)*(xb-xa)/2,n=v=>v.toFixed(1);
 const at={d:'M'+n(s.X(xa))+' '+n(s.Y(ya))+' Q'+n(s.X((xa+xb)/2))+' '+n(s.Y(yc))+' '+n(s.X(xb))+' '+n(s.Y(yb)),fill:'none',stroke:col,'stroke-width':o.w||3.8,'stroke-linecap':'round'};
 if(o.dash)at['stroke-dasharray']=o.dash;else at.pathLength=1;const e=E('path',at,p);
 if(o.draw&&e.animate){e.style.strokeDasharray='1 1';e.animate([{strokeDashoffset:1},{strokeDashoffset:0}],{duration:1000,easing:'ease-out'});}return e;}
const num=v=>v<0?'('+nf(v)+')':nf(v);
/* the substitution, in full: 1·2² − 2·2 − 3 (a factor of 1 is not written) */
function sub(F,x){let r='';if(F.a)r+=(F.a===1?'':F.a===-1?'−':nf(F.a)+'·')+num(x)+'<sup>2</sup>';
 if(F.b)r+=(r?(F.b>0?' + ':' − '):(F.b<0?'−':''))+(Math.abs(F.b)===1?'':nf(Math.abs(F.b))+'·')+num(x);
 if(F.c||!r)r+=(r?(F.c>0?' + ':' − '):(F.c<0?'−':''))+nf(Math.abs(F.c));return r;}

/* ---------- PICKQ ---------- */
$$('.gpick').forEach(b=>{const C=JSON.parse(b.dataset.cfg),svg=$('svg.gx',b),s=scale(svg),fb=$('.gfb',b),sc=$('.score',b),items=$$('.gp-t',b),idle=fb.innerHTML,T=C.tasks,inner=$('.cells',b);
 let found=T.map(()=>false),bad=null;
 const left=()=>found.filter(x=>!x).length;
 const upd=()=>{items.forEach((li,i)=>li.classList.toggle('done',found[i]));sc.textContent=(T.length-left())+' / '+T.length;};
 const coords=t=>'('+nf(t.x)+', '+nf(t.y)+')';
 function put(i,msg){const t=T[i];found[i]=true;dot(lv,s,t.x,t.y,t.col,coords(t));upd();
  if(!left()){b.classList.add('solved');if(C.curve){const e=curve(lv,s,C.curve[0],C.curve[1],C.curve[2],CORAL,{draw:true,w:4.2});if(e)lv.insertBefore(e,lv.firstChild);}
   say(fb,true,'<b>מצאתם את כל הנקודות.</b> '+C.w);}
  else say(fb,true,msg+' '+t.nm+': '+P(t.x,t.y)+'. נשארו עוד '+left()+'.');}
 function click(x,y){if(!left())return;if(bad){bad.remove();bad=null;}
  const i=T.findIndex(t=>t.x===x&&t.y===y);
  if(i>=0){if(found[i]){say(fb,'half','את הנקודה '+P(x,y)+' כבר מצאתם. חפשו את הבאה ברשימה.');return;}put(i,'<b>נכון.</b>');return;}
  bad=dot(lv,s,x,y,RED,'('+nf(x)+', '+nf(y)+')','bad');
  const on=C.fns.filter(F=>Math.abs(f(F,x)-y)<1e-9),off=C.fns.filter(F=>Math.abs(f(F,x)-y)>=1e-9);
  if(!off.length){say(fb,'half','<b>הנקודה '+P(x,y)+' נמצאת על ה'+C.fns[0].nm+',</b> אבל היא לא אחת מהנקודות שברשימה. קראו שוב מה מחפשים.');return;}
  const F=off[0];
  say(fb,false,'<b>עוד לא.</b> '+(on.length?'הנקודה '+P(x,y)+' נמצאת על ה'+on[0].nm+', אבל לא על ה'+F.nm+'.':'הנקודה '+P(x,y)+' לא נמצאת על ה'+F.nm+'.')+' מציבים '+M(V('x')+' = '+nf(x))+': '+M(V('y')+' = '+sub(F,x)+' = '+nf(f(F,x)))+', ולא '+M(nf(y))+'.');}
 const lv=live(b,svg,s,click);
 $('.gbar .shw',b).addEventListener('click',()=>{if(bad){bad.remove();bad=null;}const i=found.indexOf(false);if(i>=0)put(i,'<b>הנה.</b>');});
 $('.gbar .rst',b).addEventListener('click',()=>{lv.innerHTML='';found=T.map(()=>false);bad=null;b.classList.remove('solved');say(fb,null,idle);if(inner)$('.rst',inner).click();upd();});
 b.__gx={click,state:()=>({found:found.filter(Boolean).length,n:T.length,bad:!!bad,curve:!!$('path',lv),solved:b.classList.contains('solved')})};upd();});

/* ---------- PLAB ---------- */
const COND={neg:(a,c)=>a<0,one:(a,c)=>a!==0&&c===0,noneup:(a,c)=>a>0&&c>0};
$$('.gpar').forEach(b=>{const C=JSON.parse(b.dataset.cfg),svg=$('svg.gx',b),s=scale(svg),lv=$('.lv',svg),fb=$('.gfb',b),idle=fb.innerHTML,Q=C.missions;
 const eq=$('.lab-eq',b),wr=$('.lab-wr',b),sa=$('.lab-sa',b),sc=$('.lab-sc',b),sx=$('.lab-sx',b),va=$('.lab-va',b),vc=$('.lab-vc',b),mt=$('.lab-mt',b),mk=$('.lab-mk',b),nx=$('.nxm',b);
 let a=C.a,c=C.c,k=0,ok=false;
 const roots=()=>a===0?null:-c/a<0?[]:c===0?[0]:[-Math.sqrt(-c/a),Math.sqrt(-c/a)];
 const short=()=>{let r=V('y')+' = ';if(a)r+=(a===1?'':a===-1?'−':nf(a))+V('x')+'<sup>2</sup>';if(c||!a)r+=(a?(c>0?' + ':' − '):(c<0?'−':''))+nf(Math.abs(c));return r;};
 function draw(){lv.innerHTML='';const t=Q[k];if(t&&t.tg&&!ok)curve(lv,s,t.a,0,t.c,GREY,{dash:'10 8',w:5});
  curve(lv,s,a,0,c,CORAL,{w:4.4});
  const r=roots();if(r)r.forEach(x=>{if(inside(s,x,0)&&c!==0)E('circle',{cx:s.X(x).toFixed(1),cy:s.Y(0).toFixed(1),r:7,fill:NAVY,stroke:'#fff','stroke-width':2.5},lv);});
  if(inside(s,0,c)){E('circle',{cx:s.X(0),cy:s.Y(c),r:8.5,fill:GREEN,stroke:'#fff','stroke-width':2.5},lv);txt(lv,s.X(0)-13,s.Y(c)+(a>0?24:-10),'(0, '+nf(c)+')',{col:GREEN,anc:'end'});}}
 function text(){va.textContent=nf(a);vc.textContent=nf(c);
  eq.innerHTML=V('y')+' = <b class="ca">'+nf(a)+'</b>·'+V('x')+'<sup>2</sup> + <b class="cn">'+(c<0?'('+nf(c)+')':nf(c))+'</b>';
  wr.innerHTML='כותבים: '+M(short());
  sa.innerHTML='<b class="ca">'+M(V('a')+' = '+nf(a))+'</b> '+(a>0?'חיובי: הפרבולה מחייכת, והקודקוד למטה.':a<0?'שלילי: הפרבולה בוכה, והקודקוד למעלה.':'אין '+M(V('x')+'<sup>2</sup>')+', ולכן אין פרבולה.');
  sc.innerHTML='<b class="cn">'+M(V('c')+' = '+nf(c))+'</b> הגרף חותך את ציר '+M(V('y'))+' בנקודה '+P(0,c)+'.';
  const r=roots();sx.innerHTML='<b>ציר '+M(V('x'))+':</b> '+(r===null?(c===0?'הישר מונח על הציר.':'הישר לא חותך אותו.'):r.length===2?'שתי נקודות חיתוך.':r.length===1?'נקודה אחת: הפרבולה רק נוגעת בו.':'אין נקודות חיתוך.');
  $$('.lb',b).forEach(x=>{const d=+x.dataset.d,r=x.dataset.k==='a'?C.ar:C.cr,v=x.dataset.k==='a'?a:c;x.disabled=d<0?v<=r[0]+1e-9:v>=r[1]-1e-9;});}
 function mission(){const t=Q[k];if(!t){mk.textContent='סיימתם.';mt.innerHTML='כל המשימות הושלמו. אפשר להמשיך לשנות, ולראות מה קורה.';nx.disabled=true;return;}
  mk.textContent='משימה '+(k+1)+' מתוך '+Q.length+':';mt.innerHTML=t.t;nx.disabled=false;nx.classList.toggle('ghost',!ok);}
 function check(){const t=Q[k];if(!t||ok)return;const hit=t.cond?COND[t.cond](a,c):(t.a===undefined||Math.abs(t.a-a)<1e-9)&&(t.c===undefined||Math.abs(t.c-c)<1e-9);
  if(hit){ok=true;say(fb,true,'<b>הצלחתם.</b> '+t.w);if(k===Q.length-1)b.classList.add('solved');nx.classList.remove('ghost');draw();}}
 function set(na,nc){a=Math.round(na*1000)/1000;c=Math.round(nc*1000)/1000;draw();text();check();}
 function start(){const t=Q[k];ok=false;if(t&&t.s){a=t.s[0];c=t.s[1];}say(fb,null,idle);draw();text();mission();}
 b.addEventListener('click',e=>{const x=e.target.closest('.lb');if(!x||x.disabled)return;const d=+x.dataset.d;if(x.dataset.k==='a')set(a+d*C.astep,c);else set(a,c+d);});
 nx.addEventListener('click',()=>{if(k<Q.length){k++;start();}});
 $('.gbar .rst',b).addEventListener('click',()=>{k=0;a=C.a;c=C.c;b.classList.remove('solved');start();});
 b.__gx={set,next:()=>nx.click(),state:()=>({a,c,k,ok,solved:b.classList.contains('solved'),drawn:$$('path,line',lv).length})};start();});
})();
/* The staged solution opens over the exercise: the equation being solved is shown at the top of that window as well. */
document.querySelectorAll('.try:not(.big)').forEach(b=>{const eq=b.querySelector(':scope>.tqe'),sb=b.querySelector('.solb');if(!eq||!sb)return;
 sb.addEventListener('click',()=>{const h=document.querySelector('.more-in .more-h.tq');if(h&&!h.parentNode.querySelector('.tqe'))h.after(eq.cloneNode(true));});});
