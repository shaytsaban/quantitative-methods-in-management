# Meeting 5 on: quadratic equations and the parabola (Sarig, presentation 4). On top of content_l3lib and content_l4lib.
#   RL       a worked line of a quadratic equation, checked at both roots (± included).
#   ABC, ROOTS, VERT   the board maps: a, b, c from the equation; the roots formula; the x of the vertex.
#   TRYR     an exercise with two answers, in any order (act_l5.js).
#   PICKQ    hands-on: find points on the plane by clicking; when all are found, the curve is drawn (graph_l5.js).
#   PLAB     hands-on: change a and c, and watch the parabola (graph_l5.js).
# Colours: a purple, b blue, c green, the same in the equation, in the formula and in the numbers under it.

def RL(line, *roots):
    NCHK[0] += 1
    return root_line(line, *roots)


def ABC(a, b, c, notes=('התבנית', 'ומתחת: המספרים מהמשוואה'), n0=0, ns=None):
    cols, rows = abc_rows(a, b, c)
    return TMAP(cols, rows, list(notes), None, 1, n0, None, ns=ns)


def ROOTS(a, b, c, notes=('נוסחת השורשים', 'מציבים: כל אות, והמספר שלה'), n0=0, ns=None):
    cols, rows, ar = roots_rows(a, b, c)
    return TMAP(cols, rows, list(notes), None, 1, n0, None, ar, ns)


def VERT(a, b, frac, res, notes=('הנוסחה של הקודקוד', 'מציבים את $a$ ואת $b$'), n0=0, ns=None):
    cols, rows, ar = vertex_rows(a, b, frac, res)
    chain(' '.join(x for x in rows[1][2:] if x)); NCHK[0] += 1
    return TMAP(cols, rows, list(notes), None, 1, n0, None, ar, ns)


def _fv(a, b, c, x): return a * x * x + b * x + c


def TRYR(qid, q, roots, hints=(), steps=(), w='', num=None, expr=None, two_a=None, show=True):
    """An equation with two solutions: two boxes, in any order. roots: ('3', '-1'), as they come out of the formula.
    expr: the equation, checked at both. two_a: 2a, so that forgetting to divide by it is recognised."""
    rv = [ev(r) for r in roots]; assert len(rv) == 2 and not _close(*rv)
    if expr:
        for r in rv: eq_check(expr, {'x': r}); NCHK[0] += 1
    rows, solh = _trysol('', steps, None)
    MAN.append(dict(kind='tryr', id=qid, a=[strip(r) for r in roots], two_a=two_a, nsteps=len(steps), nhints=len(hints)))
    sh = EQ(expr, 'tqe') if expr and show else ''
    if MODE == 'pdf':
        li = ' '.join(f'{TX(r[1])} {_MI(r[0])}.' + (r[2] if len(r) > 2 else '') for r in rows if r[0] or r[1])
        return f'<div class="tryp"><p><b>{str(num) + ". " if num else ""}</b>{TX(q)}</p>{sh}<p class="tsl"><b>פתרון:</b> {li}</p><p><b>תשובה:</b> ' + MI('x₁ = ' + roots[0]) + ', ' + MI('x₂ = ' + roots[1]) + '</p></div>'
    NACT[0] += 1
    hh = ''.join(f'<div>{TX(x)}</div>' for x in hints)
    lab = f'<span class="tn">{num}</span>' if num else ''
    boxes = ''.join(f'<label class="xin" dir="ltr"><span class="xl"><i>x</i>{s} =</span><input class="ex" dir="ltr" autocomplete="off" autocapitalize="off" spellcheck="false" data-a="{strip(r)}" data-form="num" data-v="x" aria-label="x{s}"></label>' for s, r in zip('₁₂', roots))
    return (f'<div class="act try xy xr" id="{qid}" data-vars="x" data-kp="/" data-da="{two_a or ""}" data-w="{_html.escape(TX(w), quote=True)}"><div class="tq">{lab}<span>{TX(q)}</span></div>{sh}'
            f'<div class="trow"><span class="xyb" dir="ltr">{boxes}</span>{BTN}</div>'
            f'<div class="fbbar">הקלידו את שני הפתרונות, בכל סדר, ולחצו ״בדיקה״.</div><div class="hints">{hh}</div><div class="tsol" hidden>{solh}</div></div>')


def PICKQ(qid, xr, yr, tasks, w, task, fns, items=(), curve=None, W=460, before='', H=None, ys=1, yt=None, eq=True, start='לחצו על הגרף, במקום של אחת הנקודות שברשימה.'):
    """Find points by clicking the plane, in any order. tasks: (x, y, label in words). fns: the curves a point is checked on,
    (a, b, c, name): a wrong click is answered with the substitution. items: what is already drawn. curve: (a, b, c), drawn
    through the points when all are found."""
    cols = [_GRN, _NAVY, _NAVY, _PURP, _ORG, _TEAL]
    if MODE == 'pdf':
        its = list(items) + ([PAR(*curve)] if curve else []) + [PT(x, y, cols[i % 6]) for i, (x, y, _) in enumerate(tasks)]
        return ('<div class="row eq2"><div>' + GX(xr, yr, its, W=W, H=H, ys=ys, yt=yt, eq=eq) + '</div><div>'
                + TABLE(['הנקודה', 'מה היא'], [[f'$({_nm(x)}, {_nm(y)})$', nm] for x, y, nm in tasks]) + BAND('dg', w) + '</div></div>')
    for x, y, _ in tasks:
        assert xr[0] <= x <= xr[1] and yr[0] <= y <= yr[1] and x == int(x) and y == int(y)
        for a, b, c, _n in fns: assert _close(_fv(a, b, c, x), y), (qid, x, y)
        NCHK[0] += 1
    ts = {(x, y) for x, y, _ in tasks}
    bad = next([x, y] for x in range(int(xr[0]), int(xr[1]) + 1) for y in range(int(yr[0]), int(yr[1]) + 1) if (x, y) not in ts and all(abs(_fv(a, b, c, x) - y) > .5 for a, b, c, _n in fns))
    MAN.append(dict(kind='gpick', id=qid, tasks=[[x, y] for x, y, _ in tasks], bad=bad, curve=bool(curve))); NACT[0] += 1
    cfg = dict(tasks=[dict(x=x, y=y, nm=TX(nm), col=cols[i % 6]) for i, (x, y, nm) in enumerate(tasks)], w=TX(w), fns=[dict(a=a, b=b, c=c, nm=nm) for a, b, c, nm in fns], curve=curve)
    lis = ''.join(f'<li class="gp-t" data-i="{i}"><b style="background:{cols[i % 6]}">{i + 1}</b><span>{TX(nm)}</span><span class="gp-s"></span></li>' for i, (x, y, nm) in enumerate(tasks))
    return (f'<div class="act gpick gxrow" id="{qid}" data-cfg="{_html.escape(_json.dumps(cfg, ensure_ascii=False), quote=True)}"><div class="gx-col">{GX(xr, yr, items, W=W, H=H, ys=ys, yt=yt, eq=eq, live=True)}</div>'
            f'<div class="col gx-side">{before}<div class="tasktxt"><b>המשימה:</b> {TX(task)}</div><ol class="gp-list">{lis}</ol>'
            f'<div class="fbbar gfb">{TX(start)}</div><div class="actbar gbar"><button class="abtn ghost shw">הראו לי נקודה</button>{RST}<span class="score">0 / {len(tasks)}</span></div></div></div>')


def PLAB(qid, xr, yr, missions, a=1, c=0, ar=(-2, 2), cr=(-4, 5), astep=.5, W=460):
    """y = a·x² + c: two pairs of buttons, and the parabola follows. missions: dict(t, w, s=(a, c) to start from, ex=(a, c) a
    right answer (for the test), cond= a named condition, or the exact target a=, c=; tg=True shows the target dashed)."""
    if MODE == 'pdf':
        return ('<div class="row eq2"><div>' + GX(xr, yr, [PAR(1, 0, 0, _GREY, note='נקודת ההתחלה'), PAR(1, 0, 2, _TEAL, note='$c$ גדל: הפרבולה עלתה'), PAR(-1, 0, 4, _CORAL, note='$a$ שלילי: הפרבולה בוכה')], W=W, eq=True)
                + '</div><div>' + TABLE(['מה משנים', 'מה רואים'], [[x['t'], x['w']] for x in missions]) + '</div></div>')
    MAN.append(dict(kind='gpar', id=qid, a=a, c=c, astep=astep, missions=[dict(s=x.get('s'), ex=x['ex']) for x in missions])); NACT[0] += 1
    cfg = dict(a=a, c=c, ar=list(ar), cr=list(cr), astep=astep, missions=[dict({k: v for k, v in x.items() if k != 'ex'}, t=TX(x['t']), w=TX(x['w'])) for x in missions])
    ctl = lambda key, name, cl: (f'<div class="lab-ctl {cl}"><span class="lab-nm">{TX(name)}</span><button type="button" class="lb" dir="ltr" data-k="{key}" data-d="-1" aria-label="להקטין">−</button>'
                                 f'<output class="lab-v{key}" dir="ltr"></output><button type="button" class="lb" dir="ltr" data-k="{key}" data-d="1" aria-label="להגדיל">+</button></div>')
    return (f'<div class="act gpar gxrow" id="{qid}" data-cfg="{_html.escape(_json.dumps(cfg, ensure_ascii=False), quote=True)}"><div class="gx-col">{GX(xr, yr, [], W=W, eq=True, live=True)}</div>'
            f'<div class="col gx-side"><div class="lab-top"><div class="lab-eqs"><div class="lab-eq eq" dir="ltr"></div><div class="lab-wr"></div></div>'
            f'<div class="lab-ctls">{ctl("a", "$a$, כפול $x^2$", "ca")}{ctl("c", "$c$, המספר לבד", "cn")}</div></div>'
            f'<div class="lab-say"><p class="lab-sa"></p><p class="lab-sc"></p><p class="lab-sx"></p></div>'
            f'<div class="tasktxt lab-mis"><b class="lab-mk"></b> <span class="lab-mt"></span></div>'
            f'<div class="fbbar gfb">שנו את המספרים בכפתורים, והסתכלו על הפרבולה.</div><div class="actbar gbar"><button class="abtn nxm">המשימה הבאה</button>{RST}</div></div></div>')


def SOLVE(sid, tag, title, stem, steps, tip=None, kind='tip', kick=None):
    """A worked example in one column, from top to bottom: the note at the right, its calculation beside it at the left.
    steps: (math, note), one per click. Numeric lines are checked here; the others come checked ('~')."""
    stem_html = ''.join(f'<p>{TX(x)}</p>' for x in stem)
    if MODE == 'pdf':
        for m, _ in steps:
            if m and not m.startswith('~'): chain(m); NCHK[0] += 1
        li = ''.join(f'<li>{TX(n)} {_MI(m.lstrip("~")) if m.strip("~") else ""}</li>' for m, n in steps)
        S(sid, title, title, f'<div class="qstem">{stem_html}</div><ol class="steps">{li}</ol>' + (BAND(kind, tip) if tip else ''))
        return
    S(sid, title, title, f'<div class="card qstem">{stem_html}</div>' + WROWS([(i + 1, n, m) for i, (m, n) in enumerate(steps)], 'sd wide') + (BAND(kind, tip, len(steps) + 1) if tip else ''),
      kick=kick or KICK(tag), cls='qslide')


def G3(cards):
    """Three cards side by side: (title, html, text, click)."""
    if MODE == 'pdf': return '<div class="row eq2 g4">' + ''.join(f'<div><p><b>{TX(t)}</b></p>{h}<p>{TX(x)}</p></div>' for t, h, x, _ in cards) + '</div>'
    return '<div class="g3">' + ''.join((f'<div class="gcard st" data-n="{n * 10}">' if n else '<div class="gcard">') + f'<b class="ct">{TX(t)}</b>{h}<p>{TX(x)}</p></div>' for t, h, x, n in cards) + '</div>'


G.update({
 'recip': dict(h='הופכי', en='Reciprocal', p='ההופכי של מספר הוא 1 חלקי המספר.', f='ההופכי של $m$: ${f|1|m}$.', ex='ההופכי של 2 הוא ${f|1|2}$. ההופכי של ${f|1|3}$ הוא 3.', tr='מספר כפול ההופכי שלו נותן תמיד 1.'),
 'quad': dict(h='משוואה ממעלה שנייה', en='Quadratic equation', p='משוואה שבה מופיע $x^2$. אחרי סידור היא נראית כך: $ax^2 + bx + c = 0$.', f='$a$ כפול $x^2$, $b$ כפול $x$, $c$ מספר לבד.', ex='$x^2 - 2x - 3 = 0$: $a = 1$, $b = -2$, $c = -3$.', tr='לרוב יש לה שני פתרונות.'),
 'sqroot': dict(h='שורש ריבועי', en='Square root', p='איזה מספר, כפול עצמו, נותן את המספר שמתחת לשורש.', f='${r|16} = 4$, כי $4·4 = 16$.', ex='${r|25} = 5$, ${r|0} = 0$.', tr='למספר שלילי אין שורש.'),
 'rootsf': dict(h='נוסחת השורשים', en='Quadratic formula', p='הנוסחה שמוצאת את הפתרונות של משוואה ממעלה שנייה.', f='$x₁,₂ = {f|-b_±_{r|b^2 - 4·a·c}|2·a}$', ex='$x^2 - 2x - 3 = 0$: הפתרונות 3 ו-$-1$.', tr='הסימן ± אומר: חישוב אחד עם פלוס, וחישוב אחד עם מינוס.'),
 'parab': dict(h='פרבולה', en='Parabola', p='הגרף של $y = ax^2 + bx + c$.', f='$a$ חיובי: ישרה, ״מחייכת״. $a$ שלילי: הפוכה, ״בוכה״.', ex='$y = x^2 - 2x - 3$: מחייכת.', tr='היא סימטרית: שני הצדדים שלה זהים.'),
 'vertex': dict(h='קודקוד', en='Vertex', p='הנקודה שבה הפרבולה מסתובבת: הנמוכה ביותר (מינימום) או הגבוהה ביותר (מקסימום).', f='$x = {f|-b|2·a}$, ואחר כך מציבים כדי למצוא את $y$.', ex='$y = x^2 - 2x - 3$: הקודקוד $(1, -4)$.', tr='$a$ חיובי: מינימום. $a$ שלילי: מקסימום.'),
})
