  if(b.classList.contains('xr')){ /* meeting 5 on: an equation with two solutions, typed in any order (TRYR) */
   const R=ins.map(i=>ev(parse(i.dataset.a),{})),da=+b.dataset.da||0,X=t=>'<span class="m" dir="ltr"><i>x</i> = '+t+'</span>',eqn=(p,q)=>Math.abs(p-q)<1e-6*Math.max(1,Math.abs(q));
   const T=ins.map(i=>{let r=i.value.trim();if(!r)return{st:'empty'};const p=/^x\s*[₁₂12]?\s*=(.+)$/i.exec(r);if(p)r=p[1].trim();let u;try{u=parse(r);}catch(e){return{st:'bad'};}const v=ev(u,{});if(!Number.isFinite(v))return{st:'bad'};return{st:'v',v,u,lit:numLit(u)};});
   if(T.every(t=>t.st==='empty')){say(fb,null,'הקלידו את שני הפתרונות, ואז לחצו ״בדיקה״.');return;}
   if(T.some(t=>t.st==='bad')){say(fb,false,BADREAD);return;}
   T.forEach((t,k)=>{if(t.st==='v'){t.k=R.findIndex(r=>eqn(t.v,r));ins[k].classList.add(t.k>=0?'good':'badc');}});
   const V=T.filter(t=>t.st==='v'),ok=V.filter(t=>t.k>=0);
   if(V.some(t=>t.k>=0&&!t.lit)){say(fb,'half','<b>כמעט.</b> הערך נכון, אבל עדיין כתוב כתרגיל. השלימו את החישוב עד למספר אחד.');return;}
   if(ok.length===2&&ok[0].k!==ok[1].k){b.classList.add('solved');say(fb,true,'<b>נכון.</b> '+(b.dataset.w||''));return;}
   if(ok.length===2){say(fb,'half','<b>כמעט.</b> הקלדתם פעמיים אותו פתרון. לסימן ± יש שני חישובים: אחד עם פלוס, ואחד עם מינוס.');return;}
   if(ok.length===1&&V.length===1){say(fb,'half','<b>פתרון אחד נכון:</b> '+X(pretty(ok[0].u))+'. חסר הפתרון השני. הקלידו גם אותו.');return;}
   const all=f=>V.every(t=>R.some(r=>eqn(t.v,f(r))));
   if(da&&Math.abs(da)!==1&&all(r=>r*da)){say(fb,false,'<b>עדיין לא.</b> המונה נכון. נשאר לחלק ב-<span class="m" dir="ltr">2·<i>a</i> = '+String(da).replace('-','−')+'</span>.');return;}
   if(!ok.length&&all(r=>-r)){say(fb,false,'<b>עדיין לא.</b> המספרים נכונים, אבל הסימנים הפוכים. בנוסחה כתוב מינוס <span class="m" dir="ltr"><i>b</i></span>: הסימן של <span class="m" dir="ltr"><i>b</i></span> מתהפך.');return;}
   if(ok.length===1){say(fb,false,'<b>פתרון אחד נכון:</b> '+X(pretty(ok[0].u))+'. השני עדיין לא. חשבו שוב את החישוב השני, עם הסימן האחר.');return;}
   say(fb,false,'<b>עדיין לא.</b> הציבו כל מספר שמצאתם במשוואה. פתרון נכון נותן 0.'+(hints.length?' אפשר ללחוץ ״רמז״.':''));return;}
