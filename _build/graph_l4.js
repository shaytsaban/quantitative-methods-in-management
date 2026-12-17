/* ===== meeting 4 on: the clear plane (GX), its enlarged view, and the hands-on graph activities =====
   Shay, 10.12.2026: the enlarged view must show which object a step belongs to, and why; the students need real work on the
   graph itself. So: the enlarged view lists the steps beside the graph, lights up the object of the current step and dims
   the others; and four activities let the student click the plane (a point, a line through two points), fill a table whose
   points appear on the plane, and change m and n with buttons while the line follows. */
(function(){
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const NS='http://www.w3.org/2000/svg';
const say=(el,ok,html)=>{el.className='fbbar gfb '+(ok===true?'good':ok===false?'wrong':ok==='half'?'half':'');el.innerHTML=html;};
const nf=v=>{v=Math.round(v*1e6)/1e6;return String(v).replace('-','−');};
const M=h=>'<span class="m" dir="ltr">'+h+'</span>',V=c=>'<i>'+c+'</i>';
const P=(x,y)=>M('('+nf(x)+', '+nf(y)+')');
const NAVY='#1b2d55',CORAL='#e0533a',BLUE='#1f56b3',GREEN='#22741f',RED='#d43d4a',GREY='#8a93aa';
function E(tag,a,p){const e=document.createElementNS(NS,tag);for(const k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e;}
function scale(svg){const s=JSON.parse(svg.dataset.s);s.X=v=>s.L+(v-s.x0)*s.sx;s.Y=v=>s.T+(s.y1-v)*s.sy;return s;}
/* a click on the plane, in the numbers of the plane: by the box of the svg on the screen, so it holds under any zoom */
function at(svg,s,ev){const r=svg.getBoundingClientRect(),vb=svg.viewBox.baseVal;const px=vb.x+(ev.clientX-r.left)/r.width*vb.width,py=vb.y+(ev.clientY-r.top)/r.height*vb.height;
 return{x:s.x0+(px-s.L)/s.sx,y:s.y1-(py-s.T)/s.sy};}
const inside=(s,x,y)=>x>=s.x0-1e-9&&x<=s.x1+1e-9&&y>=s.y0-1e-9&&y<=s.y1+1e-9;
function ends(s,m,n){let xa=s.x0,xb=s.x1;if(m){const c=[(s.y0-n)/m,(s.y1-n)/m].sort((a,b)=>a-b);xa=Math.max(xa,c[0]);xb=Math.min(xb,c[1]);}else if(n<s.y0||n>s.y1)return null;if(xa>=xb)return null;return[xa,m*xa+n,xb,m*xb+n];}
function txt(p,x,y,str,o){o=o||{};const t=E('text',{x:x.toFixed(1),y:y.toFixed(1),'font-size':o.fs||17,'text-anchor':o.anc||'start',fill:o.col||NAVY,'font-weight':800,class:'hal'},p);t.textContent=str;return t;}
function dot(p,s,x,y,col,lab,cls){const g=E('g',{class:'gd '+(cls||'')},p);E('circle',{cx:s.X(x).toFixed(1),cy:s.Y(y).toFixed(1),r:8,fill:col,stroke:'#fff','stroke-width':2.5},g);
 if(lab){const right=s.X(x)<s.L+(s.x1-s.x0)*s.sx-96,up=s.Y(y)>s.T+26;txt(g,s.X(x)+(right?11:-11),s.Y(y)+(up?-11:24),lab,{col,anc:right?'start':'end'});}
 requestAnimationFrame(()=>g.classList.add('on'));return g;}
function line(p,s,m,n,col,o){o=o||{};const e=ends(s,m,n);if(!e)return null;const a={x1:s.X(e[0]).toFixed(1),y1:s.Y(e[1]).toFixed(1),x2:s.X(e[2]).toFixed(1),y2:s.Y(e[3]).toFixed(1),stroke:col,'stroke-width':o.w||3.8,'stroke-linecap':'round'};
 if(o.dash)a['stroke-dasharray']=o.dash;else a.pathLength=1;const l=E('line',a,p);
 if(o.draw&&l.animate){l.style.strokeDasharray='1 1';l.animate([{strokeDashoffset:1},{strokeDashoffset:0}],{duration:800,easing:'ease-out'});}return l;}
const eqH=(m,n)=>{let r=V('y')+' = ';if(m===0)return r+nf(n);r+=(m===1?'':m===-1?'−':nf(m))+V('x');if(n!==0)r+=(n>0?' + ':' − ')+nf(Math.abs(n));return r;};
const eqS=(m,n)=>{let r='y = ';if(m===0)return r+nf(n);r+=(m===1?'':m===-1?'−':nf(m))+'x';if(n!==0)r+=(n>0?' + ':' − ')+nf(Math.abs(n));return r;};
const wx=x=>x===0?null:nf(Math.abs(x))+' '+(x>0?'ימינה':'שמאלה'),wy=y=>y===0?null:nf(Math.abs(y))+' '+(y>0?'למעלה':'למטה');
const way=(x,y)=>{const a=wx(x),b=wy(y);return a&&b?a+', ואז '+b:a?a+', ונשארים על ציר '+M(V('x')):b?'נשארים על ציר '+M(V('y'))+', ו-'+b:'ראשית הצירים';};
/* a live plane: clicks and a ghost dot that follows the pointer along the grid */
function live(b,svg,s,onClick){let ghost=null;const lv=$('.lv',svg);
 const snap=ev=>{const p=at(svg,s,ev);const x=Math.round(p.x),y=Math.round(p.y);return inside(s,x,y)?{x,y}:null;};
 svg.addEventListener('pointermove',ev=>{const p=snap(ev);if(!p||b.classList.contains('solved')){if(ghost){ghost.remove();ghost=null;}return;}
  if(!ghost)ghost=E('circle',{r:8,class:'ghost'},svg);ghost.setAttribute('cx',s.X(p.x));ghost.setAttribute('cy',s.Y(p.y));});
 svg.addEventListener('pointerleave',()=>{if(ghost){ghost.remove();ghost=null;}});
 svg.addEventListener('click',ev=>{const p=snap(ev);if(p)onClick(p.x,p.y);});return lv;}

/* ---------- PLOTQ: click the plane where the point is ---------- */
$$('.gplot').forEach(b=>{const C=JSON.parse(b.dataset.cfg),svg=$('svg.gx',b),s=scale(svg),fb=$('.gfb',b),sc=$('.score',b),items=$$('.gp-t',b),idle=fb.innerHTML,T=C.tasks;
 let k=0,done=[],bad=null;
 const upd=()=>{items.forEach((li,i)=>{li.classList.toggle('cur',i===k);li.classList.toggle('done',!!done[i]);});sc.textContent=done.filter(Boolean).length+' / '+T.length;};
 const nm=t=>M(t.nm+' = ('+nf(t.x)+', '+nf(t.y)+')');
 function place(t){const g=E('g',{class:'gwk'},lv);
  if(t.x!==0)E('line',{x1:s.X(0),y1:s.Y(0),x2:s.X(t.x),y2:s.Y(0),stroke:t.col,'stroke-width':4,'stroke-linecap':'round',opacity:.55},g);
  if(t.y!==0)E('line',{x1:s.X(t.x),y1:s.Y(0),x2:s.X(t.x),y2:s.Y(t.y),stroke:t.col,'stroke-width':4,'stroke-linecap':'round',opacity:.55,'stroke-dasharray':'2 7'},g);
  dot(lv,s,t.x,t.y,t.col,t.nm+' ('+nf(t.x)+', '+nf(t.y)+')');}
 function why(t,x,y){
  if(x===t.y&&y===t.x&&t.x!==t.y)return 'הפכתם את הסדר. קודם '+M(V('x'))+': ימינה או שמאלה. אחר כך '+M(V('y'))+': למעלה או למטה.';
  if(x===-t.x&&y===t.y&&t.x)return 'כאן '+M(V('x')+' = '+nf(t.x))+(t.x>0?', מספר חיובי: הולכים ימינה.':', מספר שלילי: הולכים שמאלה.');
  if(y===-t.y&&x===t.x&&t.y)return 'כאן '+M(V('y')+' = '+nf(t.y))+(t.y>0?', מספר חיובי: הולכים למעלה.':', מספר שלילי: הולכים למטה.');
  if(x===t.x)return 'ה-'+M(V('x'))+' נכון. בדקו את '+M(V('y')+' = '+nf(t.y))+': '+(wy(t.y)||'נשארים על ציר '+M(V('x')))+'.';
  if(y===t.y)return 'ה-'+M(V('y'))+' נכון. בדקו את '+M(V('x')+' = '+nf(t.x))+': '+(wx(t.x)||'נשארים על ציר '+M(V('y')))+'.';
  return 'מתחילים בראשית הצירים: '+way(t.x,t.y)+'.';}
 const after=msg=>{k++;upd();if(k>=T.length){b.classList.add('solved');say(fb,true,'<b>סימנתם את כל הנקודות.</b> '+C.w);}else say(fb,true,msg+' עכשיו הנקודה '+nm(T[k])+'.');};
 function click(x,y){if(k>=T.length)return;if(bad){bad.remove();bad=null;}const t=T[k];
  if(x===t.x&&y===t.y){place(t);done[k]='ok';after('<b>נכון.</b> '+way(t.x,t.y)+'.');return;}
  bad=dot(lv,s,x,y,RED,'('+nf(x)+', '+nf(y)+')','bad');say(fb,false,'<b>עוד לא.</b> סימנתם את '+P(x,y)+'. '+why(t,x,y));}
 const lv=live(b,svg,s,click);
 $('.gbar .shw',b).addEventListener('click',()=>{if(k>=T.length)return;if(bad){bad.remove();bad=null;}const t=T[k];place(t);done[k]='shown';after('<b>הנקודה '+nm(t)+':</b> '+way(t.x,t.y)+'.');});
 $('.gbar .rst',b).addEventListener('click',()=>{lv.innerHTML='';k=0;done=[];bad=null;b.classList.remove('solved');say(fb,null,idle);upd();});
 b.__gx={click,state:()=>({k,done:done.slice(),n:T.length,dots:$$('.gd:not(.bad)',lv).length})};upd();});

/* ---------- DRAWQ: two clicks on the line draw it ---------- */
$$('.gdraw').forEach(b=>{const C=JSON.parse(b.dataset.cfg),svg=$('svg.gx',b),s=scale(svg),fb=$('.gfb',b),inner=$('.cells',b),idle=fb.innerHTML,m=C.m,n=C.n;let pts=[],solved=false;
 const on=(x,y)=>Math.abs(y-(m*x+n))<1e-9;
 const sub=x=>nf(m)+'·'+(x<0?'('+nf(x)+')':nf(x))+(n?(n>0?' + ':' − ')+nf(Math.abs(n)):'');
 function redraw(anim){lv.innerHTML='';if(solved){line(lv,s,m,n,CORAL,{draw:anim});const e=ends(s,m,n);const xl=e[0]+(e[2]-e[0])*.8;txt(lv,s.X(xl)+12,s.Y(m*xl+n)+(m>0?18:-10),eqS(m,n),{col:CORAL,fs:18});}
  pts.forEach(p=>dot(lv,s,p.x,p.y,p.bad?RED:NAVY,'('+nf(p.x)+', '+nf(p.y)+')',p.bad?'bad':''));}
 function click(x,y){if(solved)return;pts=pts.filter(p=>!p.bad);
  if(pts.some(p=>p.x===x&&p.y===y)){redraw();say(fb,'half','הנקודה '+P(x,y)+' כבר מסומנת. בחרו עוד נקודה, אחרת, על הישר.');return;}
  const ok=on(x,y);pts.push({x,y,bad:!ok});
  if(!ok){redraw();say(fb,false,'<b>הנקודה '+P(x,y)+' לא על הישר.</b> מציבים '+M(V('x')+' = '+nf(x))+': '+M(V('y')+' = '+sub(x)+' = '+nf(m*x+n))+', ולא '+M(nf(y))+'. לחצו על נקודה אחרת.');return;}
  if(pts.length<2){redraw();say(fb,true,'<b>נקודה ראשונה על הישר:</b> '+P(x,y)+'. עכשיו עוד נקודה אחת.');return;}
  solved=true;b.classList.add('solved');redraw(true);say(fb,true,'<b>נכון.</b> '+C.w);}
 const lv=live(b,svg,s,click);
 $('.gbar .shw',b).addEventListener('click',()=>{if(inner&&!inner.classList.contains('solved'))$('.shw',inner).click();pts=C.show.map(p=>({x:p[0],y:p[1]}));solved=true;b.classList.add('solved');redraw(true);say(fb,true,'<b>שתי נקודות של הישר:</b> '+P(pts[0].x,pts[0].y)+' ו-'+P(pts[1].x,pts[1].y)+'. מעבירים דרכן קו, וזה הישר.');});
 $('.gbar .rst',b).addEventListener('click',()=>{if(inner)$('.rst',inner).click();pts=[];solved=false;b.classList.remove('solved');lv.innerHTML='';say(fb,null,idle);});
 b.__gx={click,state:()=>({n:pts.length,bad:pts.filter(p=>p.bad).length,solved,line:!!$('line',lv)})};});

/* ---------- LAB: change m and n, and watch the line ---------- */
$$('.glab').forEach(b=>{const C=JSON.parse(b.dataset.cfg),svg=$('svg.gx',b),s=scale(svg),lv=$('.lv',svg),fb=$('.gfb',b),idle=fb.innerHTML,Q=C.missions;
 const eq=$('.lab-eq',b),wr=$('.lab-wr',b),sm=$('.lab-sm',b),sn=$('.lab-sn',b),vm=$('.lab-vm',b),vn=$('.lab-vn',b),mt=$('.lab-mt',b),mk=$('.lab-mk',b),nx=$('.nxm',b);
 let m=C.m,n=C.n,k=0,ok=false;
 function draw(){lv.innerHTML='';const t=Q[k];
  if(t&&t.tg&&!ok)line(lv,s,t.m,t.n,GREY,{dash:'10 8',w:5});
  line(lv,s,m,n,CORAL,{w:4.4});
  /* one stair of the slope: one step right, and m up or down */
  let x0=null;for(const c of [1,2,0,-2,-3,3,-1,-4]){const ya=m*c+n,yb=m*(c+1)+n;if(c>=s.x0&&c+1<=s.x1&&Math.min(ya,yb)>=s.y0+.3&&Math.max(ya,yb)<=s.y1-.3){x0=c;break;}}
  if(x0!==null){const ya=m*x0+n,yb=m*(x0+1)+n,g=E('g',{},lv);
   E('line',{x1:s.X(x0),y1:s.Y(ya),x2:s.X(x0+1),y2:s.Y(ya),stroke:NAVY,'stroke-width':3,'stroke-dasharray':'6 5'},g);txt(g,(s.X(x0)+s.X(x0+1))/2,s.Y(ya)+(m>=0?21:-9),'+1',{anc:'middle',col:NAVY});
   if(m){E('line',{x1:s.X(x0+1),y1:s.Y(ya),x2:s.X(x0+1),y2:s.Y(yb),stroke:BLUE,'stroke-width':4,'stroke-dasharray':'6 5'},g);txt(g,s.X(x0+1)+9,(s.Y(ya)+s.Y(yb))/2+6,(m>0?'+':'−')+nf(Math.abs(m)),{col:BLUE,fs:18});}}
  if(inside(s,0,n)){const g=E('g',{},lv);E('circle',{cx:s.X(0),cy:s.Y(n),r:8.5,fill:GREEN,stroke:'#fff','stroke-width':2.5},g);txt(g,s.X(0)-12,s.Y(n)-10,'(0, '+nf(n)+')',{col:GREEN,anc:'end'});}}
 function text(){vm.textContent=nf(m);vn.textContent=nf(n);
  eq.innerHTML=V('y')+' = <b class="cm">'+nf(m)+'</b>·'+V('x')+' + <b class="cn">'+(n<0?'('+nf(n)+')':nf(n))+'</b>';
  wr.innerHTML='כותבים: '+M(eqH(m,n));
  sm.innerHTML='<b class="cm">'+M(V('m')+' = '+nf(m))+'</b> '+(m>0?'הישר עולה. על כל צעד ימינה: '+nf(m)+' למעלה.':m<0?'הישר יורד. על כל צעד ימינה: '+nf(-m)+' למטה.':'הישר אופקי: '+M(V('y'))+' לא משתנה.');
  sn.innerHTML='<b class="cn">'+M(V('n')+' = '+nf(n))+'</b> הישר חותך את ציר '+M(V('y'))+' בנקודה '+P(0,n)+'.';
  $$('.lb',b).forEach(x=>{const key=x.dataset.k,d=+x.dataset.d,r=key==='m'?C.mr:C.nr,v=key==='m'?m:n;x.disabled=d<0?v<=r[0]+1e-9:v>=r[1]-1e-9;});}
 function mission(){const t=Q[k];if(!t){mk.textContent='סיימתם.';mt.innerHTML='כל המשימות הושלמו. אפשר להמשיך לשנות את '+M(V('m'))+' ואת '+M(V('n'))+', ולראות מה קורה.';nx.disabled=true;return;}
  mk.textContent='משימה '+(k+1)+' מתוך '+Q.length+':';mt.innerHTML=t.t;nx.disabled=false;nx.classList.toggle('ghost',!ok);}
 function check(){const t=Q[k];if(!t||ok)return;if((t.m===undefined||Math.abs(t.m-m)<1e-9)&&(t.n===undefined||Math.abs(t.n-n)<1e-9)){ok=true;say(fb,true,'<b>הצלחתם.</b> '+t.w);if(k===Q.length-1)b.classList.add('solved');nx.classList.remove('ghost');draw();}}
 function set(nm_,nn_){m=Math.round(nm_*1000)/1000;n=Math.round(nn_*1000)/1000;draw();text();check();}
 function start(){const t=Q[k];ok=false;if(t&&t.s){m=t.s[0];n=t.s[1];}say(fb,null,idle);draw();text();mission();}
 b.addEventListener('click',e=>{const x=e.target.closest('.lb');if(!x||x.disabled)return;const d=+x.dataset.d;if(x.dataset.k==='m')set(m+d*C.ms,n);else set(m,n+d*C.ns);});
 nx.addEventListener('click',()=>{if(k<Q.length){k++;start();}});
 $('.gbar .rst',b).addEventListener('click',()=>{k=0;m=C.m;n=C.n;b.classList.remove('solved');start();});
 b.__gx={set,next:()=>nx.click(),state:()=>({m,n,k,ok,solved:b.classList.contains('solved'),lines:$$('line',lv).length})};start();});

/* ---------- TABLINE: every right value of the table puts its point on the plane; the last one draws the line ---------- */
$$('.gtab').forEach(b=>{const svg=$('svg.gx',b),tab=$('table',b),rows=$$('tr',tab).filter(r=>r.querySelector('input.ex')),tl=$$('.tl',svg);let was=false;
 const sync=()=>{rows.forEach((r,i)=>{const ok=$$('input.ex',r).every(x=>x.classList.contains('good'));$$('.tp[data-i="'+i+'"]',svg).forEach(g=>g.classList.toggle('on',ok));});
  const all=b.classList.contains('solved');if(all!==was){was=all;tl.forEach(g=>{g.classList.toggle('on',all);const l=$('line,path',g);if(all&&l&&l.animate)l.animate([{strokeDashoffset:1},{strokeDashoffset:0}],{duration:900,easing:'ease-out'});});}};
 const mo=new MutationObserver(sync);mo.observe(b,{attributes:true,attributeFilter:['class']});mo.observe(tab,{subtree:true,attributes:true,attributeFilter:['class']});
 sync();});
/* Enter in a box, or leaving it, checks at once: the point appears while the student is still in the table */
$$('.gtab,.cells.autochk').forEach(b=>{const go=()=>{const c=$('.chk',b);if(c)c.click();};
 $$('input.ex',b).forEach(i=>{i.addEventListener('keydown',e=>{if(e.key==='Enter')setTimeout(go,0);});i.addEventListener('change',()=>{if(i.value.trim())go();});});});

/* ---------- the enlarged view: the graph, the list of its steps beside it, and the reason of the current step ---------- */
const ov=document.createElement('div');ov.id='gxov';ov.className='gxov';ov.setAttribute('dir','rtl');
ov.innerHTML='<div class="gxo-box"><div class="gxo-top"><b class="gxo-t"></b><button class="gxo-x" type="button">סגירה ✕</button></div>'
 +'<div class="gxo-mid"><div class="gxo-side"><div class="gxo-q"></div><b class="gxo-h">מה רואים בגרף, לפי הסדר</b><ol class="gxo-list"></ol></div><div class="gxo-svg"></div></div>'
 +'<div class="gxo-bar"><button class="gxo-prev" type="button">→ הקודם</button><div class="gxo-cap"></div><span class="gxo-k"></span><button class="gxo-next" type="button">הבא ←</button></div></div>';
document.body.appendChild(ov);
const box=$('.gxo-svg',ov),cap=$('.gxo-cap',ov),kk=$('.gxo-k',ov),list=$('.gxo-list',ov);let steps=[],k=0,last=0,sum='';
const START='כך מתחילים: מערכת הצירים. לחצו ״הבא״, והגרף ייבנה שלב אחר שלב.';
function render(){const n=steps.length,full=k>n;
 steps.forEach((grp,i)=>{const on=i<k,curS=!full&&i===k-1;grp.els.forEach(e=>{e.classList.toggle('gz-on',on);e.classList.toggle('gz-cur',curS);e.classList.toggle('gz-old',on&&!curS&&!full);
   const l=e.querySelector('line[pathLength],path[pathLength]');if(l){l.style.strokeDashoffset=on?'0':'1';if(on&&curS&&k===last+1&&l.animate)l.animate([{strokeDashoffset:1},{strokeDashoffset:0}],{duration:1000,easing:'ease-out'});}});
  grp.li.classList.toggle('cur',curS);grp.li.classList.toggle('done',on&&!curS);});
 last=k;
 cap.innerHTML=k===0?START:full?('<b>התמונה המלאה.</b> '+sum):('<b style="color:'+steps[k-1].col+'">'+steps[k-1].t+':</b> '+steps[k-1].c);
 kk.textContent=full?'התמונה המלאה':'שלב '+k+' מתוך '+n;
 $('.gxo-prev',ov).disabled=k===0;$('.gxo-next',ov).disabled=k>=n+(n>1?1:0);
 const c=$('.gxo-li.cur',list);if(c&&c.scrollIntoView)c.scrollIntoView({block:'nearest'});}
function open(w){const svg=$('svg.gx',w).cloneNode(true);
 svg.querySelectorAll('*').forEach(e=>{if(e.classList){[...e.classList].forEach(c=>{if(c==='st'||c==='show'||c.startsWith('an-'))e.classList.remove(c);});}e.removeAttribute('data-n');});
 svg.classList.add('gz');box.innerHTML='';box.appendChild(svg);list.innerHTML='';
 const by={};$$('[data-z]',svg).forEach(e=>{(by[e.dataset.z]=by[e.dataset.z]||[]).push(e);});
 steps=Object.keys(by).map(Number).sort((a,b)=>a-b).map((z,i)=>{const els=by[z],h=els.find(e=>e.dataset.zt)||els[0];const li=document.createElement('li');li.className='gxo-li';
  li.innerHTML='<i class="mk '+(h.dataset.mk||'st')+'" style="background:'+h.dataset.col+'"></i><span>'+(h.dataset.zt||'')+'</span>';li.addEventListener('click',()=>{k=i+1;render();});list.appendChild(li);
  return{els,li,t:h.dataset.zt||'',c:h.dataset.zc||'',col:h.dataset.col||NAVY};});
 const s=w.closest('.slide'),h=s&&s.querySelector('h2');$('.gxo-t',ov).textContent=h?h.textContent:'';
 $('.gxo-q',ov).innerHTML=w.dataset.q||'';$('.gxo-q',ov).hidden=!w.dataset.q;sum=w.dataset.sum||'כל החלקים יחד.';
 k=0;last=0;ov.classList.add('open');render();}
function close(){ov.classList.remove('open');box.innerHTML='';}
const next=()=>{if(k<steps.length+(steps.length>1?1:0)){k++;render();}},prev=()=>{if(k>0){k--;render();}};
$('.gxo-next',ov).addEventListener('click',next);$('.gxo-prev',ov).addEventListener('click',prev);$('.gxo-x',ov).addEventListener('click',close);
box.addEventListener('click',next);ov.addEventListener('click',e=>{if(e.target===ov)close();});
/* the button on a plane opens its enlarged view, before the deck reads the click as "next step" */
document.addEventListener('click',e=>{const z=e.target.closest&&e.target.closest('.slide .gxz');if(!z)return;e.stopPropagation();e.preventDefault();open(z.closest('.gxw'));},true);
addEventListener('keydown',e=>{if(!ov.classList.contains('open'))return;e.stopImmediatePropagation();
 if(e.key==='ArrowLeft'||e.key===' '||e.key==='Enter'||e.key==='PageDown'){e.preventDefault();next();}
 else if(e.key==='ArrowRight'||e.key==='PageUp'||e.key==='Backspace'){e.preventDefault();prev();}
 else if(e.key==='Escape'){e.preventDefault();close();}},true);
window.__gx4={$,$$,E,M,V,P,scale,live,inside,txt,dot,line,say,nf,NAVY,CORAL,RED,GREY,GREEN};
window.__gzoom={open,next,prev,close,state:()=>({k,n:steps.length,open:ov.classList.contains('open')})};
})();
