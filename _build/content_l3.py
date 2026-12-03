# Meeting 3, in deck order. Run through build_deck.py 3 / build_summary.py 3.
# Built 2026-11-26. At the academic supervisor's request percentages are TAUGHT in class (part 1), and inequalities are not
# taught for now (content_later_ineq.py). Then the syllabus topics of meeting 3: the function, domain and range; the linear
# function; parallel and perpendicular lines; intersection points.
# Lessons from meeting 2 (Shay's board annotations, 26.11), applied on every slide here:
#  - no expression "in the air": every expression is built from the story or from the previous line, in view;
#  - a numeric example under every rule; nothing decorative (the balance-scale slide was dropped);
#  - one technique per task, his: move terms so the unknown's coefficient stays positive, the operation beside the line
#    ("/ :2"), substitution with the substituted expression highlighted and in brackets;
#  - in class, a worked slide (one line per click, the reason on every line) before students try alone;
#  - the question never prescribes a different technique from the one taught.
import math as _math

LMETA = dict(date='', h1=('אחוזים, פונקציות', 'והקו הישר'), title='אחוזים, פונקציות והקו הישר',
             sub='אחוזים: מקדם שינוי, שינויים ברצף ושיעור שינוי. פונקציה, תחום וטווח. הקו הישר: שיפוע, משוואה משתי נקודות, מקבילים ומאונכים, ונקודת חיתוך. כל נושא נפתח בדוגמה, ומגיע לכלל רק אחריה.',
             cover='חזרה על מפגש 2; אחוזים: אחוז מסכום, מקדם שינוי, שני שינויים ברצף, שיעור שינוי ומחיר מקורי בעזרת משוואה; מושג הפונקציה, הצבה, תחום הגדרה וטווח; הפונקציה הלינארית: שיפוע ונקודת חיתוך עם ציר y, חיתוך עם הצירים, משוואת ישר דרך שתי נקודות, ישרים מקבילים ומאונכים; נקודת חיתוך של שני ישרים; תרגול עצמי לפי נושאים, עם פתרון מפורט.',
             next_h='משוואה ממעלה שנייה, והפרבולה', next_t='מפגש 4 ממשיך מהקו הישר אל הפרבולה: פתרון משוואה ממעלה שנייה, נקודות החיתוך של פרבולה עם הצירים, הקודקוד שלה, וחיתוך בין שתי פרבולות.')
TOTAL_PARTS = 5

G.update({
 'func': dict(h='פונקציה', en='Function', p='כלל שנותן לכל מספר שנכנס מספר אחד בלבד שיוצא.', f='התאמה שמתאימה לכל ערך של $x$ בתחום ההגדרה ערך אחד ויחיד של $y$.', ex='במונית $f(x) = 4x + 10$: לכל מרחק $x$, מחיר אחד.', tr='מותר ששני מספרים שונים ייתנו אותו $y$. אסור ש-$x$ אחד ייתן שני ערכים.'),
 'range': dict(h='טווח', en='Range', p='כל הערכים ש-$y$ יכול לקבל.', f='קבוצת הערכים שהפונקציה מקבלת, כאשר $x$ עובר על כל תחום ההגדרה.', ex='$y = x^2$: הטווח הוא $y ≥ 0$, כי ריבוע אף פעם לא שלילי.', tr='תחום: מה נכנס ($x$). טווח: מה יוצא ($y$).'),
 'linear': dict(h='פונקציה לינארית', en='Linear function', p='פונקציה שהגרף שלה הוא קו ישר.', f='פונקציה מהצורה $y = mx + n$.', ex='$y = 4x + 10$.', tr='$x$ מופיע בחזקה 1 בלבד. $y = x^2$ אינה לינארית.'),
 'slope': dict(h='שיפוע', en='Slope', p='בכמה $y$ משתנה כש-$x$ גדל ב-1.', f='המקדם $m$ במשוואה $y = mx + n$. משתי נקודות: ההפרש ב-$y$ חלקי ההפרש ב-$x$.', ex='מ-$(1, 14)$ ל-$(3, 22)$: $m = 8/2 = 4$.', tr='שיפוע שלילי: הקו יורד. שיפוע 0: הקו אופקי.'),
 'yint': dict(h='נקודת החיתוך עם ציר y', en='y-intercept', p='הערך של $y$ כש-$x = 0$.', f='המספר $n$ במשוואה $y = mx + n$: הישר חותך את ציר $y$ בנקודה $(0, n)$.', ex='$y = 2x - 4$ חותך את ציר $y$ ב-$(0, -4)$.', tr='$n$ נקרא עם הסימן שלו.'),
 'parallel': dict(h='ישרים מקבילים', en='Parallel lines', p='ישרים עם אותו שיפוע, שלא נפגשים אף פעם.', f='שני ישרים מקבילים כאשר $m_1 = m_2$, ו-$n$ שונה.', ex='$y = 2x + 1$ ו-$y = 2x + 5$.', tr='אותו שיפוע ואותו $n$: זה אותו ישר.'),
 'perp': dict(h='ישרים מאונכים', en='Perpendicular lines', p='ישרים שנחתכים בזווית ישרה.', f='שני ישרים מאונכים כאשר מכפלת השיפועים שלהם היא $-1$.', ex='$y = 2x + 1$ ו-$y = -0.5x + 4$: $2·(-0.5) = -1$.', tr='השיפוע המאונך: הופכים את השבר ומחליפים סימן. 2 הופך ל-$-1/2$.'),
 'inter': dict(h='נקודת חיתוך', en='Intersection point', p='נקודה שנמצאת על שני הגרפים.', f='זוג $(x, y)$ שמקיים את שתי המשוואות. זה הפתרון של מערכת המשוואות.', ex='$y = 4x + 10$ ו-$y = 6x + 4$ נחתכים ב-$(3, 22)$.', tr='אחרי שמוצאים את $x$, חוזרים לאחת המשוואות כדי למצוא את $y$.'),
})


# ---------------------------------------------------------------- lesson 3 helpers
def SYS(*eqs, n=0):
    """Two equations, one under the other, with the system bracket on the left."""
    h = '<div class="sys" dir="ltr">' + ''.join(f'<span class="sysl">{PM(e)}</span>' for e in eqs) + '</div>'
    return ST(n, h, cls='pop') if n else h


def CHK(line_, *ats, **at):
    """A worked line that is true only at given values (a slope, an intercept, a point): checked there, then shown
    unchecked by the generic line check (which would read the letters as free variables)."""
    for a in (ats or (at,)):
        eq_check(line_, {k: float(v) for k, v in a.items()}); NCHK[0] += 1
    return '~' + line_


def TAIL(m):
    """A line 'f(3) = 4·3 + 10 = 22': everything after the first '=' is checked as a numeric chain."""
    chain(m.split('=', 1)[1]); NCHK[0] += 1
    return '~' + m


def MINI(n0, rows):
    """A short worked solution inside a slide: one numbered line per click. Rows are already checked (CHK / TAIL / '~')."""
    out = ''
    for i, (m, note) in enumerate(rows):
        if not m.startswith('~'): chain(m); NCHK[0] += 1
        m = m.lstrip('~')
        out += ST(n0 + i, f'<div class="wn"><b>{i + 1}</b><span>{TX(note)}</span></div>{EQ(m) if m else ""}', cls='wkr' + (' fin' if i == len(rows) - 1 else ''))
    return f'<div class="wk xs">{out}</div>'


def _num(v):
    v = round(v, 6)
    s = str(int(v)) if v == int(v) else str(v)
    return s.replace('-', '−')


def _nm(v):
    v = round(v, 4)
    return str(int(v)) if v == int(v) else str(v)


def _eqs(m, b):
    """The equation of a line as plain math: y = 2x - 4."""
    if m == 0: return f'y = {_nm(b)}'
    mx = 'x' if m == 1 else '-x' if m == -1 else f'{_nm(m)}x'
    if b == 0: return f'y = {mx}'
    return f'y = {mx} {"+" if b > 0 else "-"} {_nm(abs(b))}'


def _gz(n, inner, anim='fade', z=0, cap='', cls=''):
    """One group of a plane: revealed on slide click n, and step z of the enlarged view (caption cap, HTML)."""
    za = f' data-z="{z}" data-zc="{_html.escape(TX(cap), quote=True)}"' if z else ''
    if n: return f'<g class="st an-{anim} {cls}" data-n="{n * 10}"{za}>{inner}</g>'
    return f'<g class="{cls}"{za}>{inner}</g>'


def PLANE(xr, yr, lines=(), pts=(), tris=(), marks=(), guides=(), W=440, H=None, xs=1, ys=1, xt=None, yt=None, eq=False, n=0, mw=None):
    """A coordinate plane, numbers and math only (no Hebrew inside the SVG).
    lines: dicts m, b, col, n (slide click), lab (small label on the slide), at, dx, dy, anchor.
    pts: (x, y, col, n, label, anchor, caption). tris: slope triangles (x1, y1, x2, y2, col, n, n2). marks: right angles
    (x, y, m1, m2, n). guides: dashed drops from a point to both axes (x, y, n). eq: the same unit on both axes.
    Clicking the plane opens it full screen, built step by step (gzoom_l3.js): every group carries data-z (its step) and
    data-zc (the caption). Each line brings its intercepts with the axes and a large equation label, shown only there."""
    L, R, T, B = 40, 16, 14, 32
    x0, x1 = xr; y0, y1 = yr
    if eq or H is None:
        H = int(round(T + B + (W - L - R) * (y1 - y0) / (x1 - x0))) if eq else 340
    sx = (W - L - R) / (x1 - x0); sy = (H - T - B) / (y1 - y0)
    X = lambda v: L + (v - x0) * sx
    Y = lambda v: T + (y1 - v) * sy
    inside = lambda x, y: x0 - 1e-9 <= x <= x1 + 1e-9 and y0 - 1e-9 <= y <= y1 + 1e-9
    xt, yt = xt or xs, yt or ys
    g = ''
    v = _math.ceil(x0 / xs) * xs
    while v <= x1 + 1e-9:
        g += f'<line x1="{X(v):.1f}" y1="{T}" x2="{X(v):.1f}" y2="{H - B}" stroke="#ebe6da" stroke-width="1.2"/>'; v += xs
    v = _math.ceil(y0 / ys) * ys
    while v <= y1 + 1e-9:
        g += f'<line x1="{L}" y1="{Y(v):.1f}" x2="{W - R}" y2="{Y(v):.1f}" stroke="#ebe6da" stroke-width="1.2"/>'; v += ys
    ay = Y(0) if y0 <= 0 <= y1 else Y(y0)
    ax = X(0) if x0 <= 0 <= x1 else X(x0)
    g += (f'<line x1="{L - 6}" y1="{ay:.1f}" x2="{W - R + 6}" y2="{ay:.1f}" stroke="#1b2d55" stroke-width="2.2"/>'
          f'<polygon points="{W - R + 12},{ay:.1f} {W - R + 2},{ay - 5:.1f} {W - R + 2},{ay + 5:.1f}" fill="#1b2d55"/>'
          f'<line x1="{ax:.1f}" y1="{H - B + 6}" x2="{ax:.1f}" y2="{T - 6}" stroke="#1b2d55" stroke-width="2.2"/>'
          f'<polygon points="{ax:.1f},{T - 12} {ax - 5:.1f},{T - 2} {ax + 5:.1f},{T - 2}" fill="#1b2d55"/>'
          + _t(W - R + 4, ay - 10, 'x', 18, '#1b2d55') + _t(ax + 12, T + 2, 'y', 18, '#1b2d55'))
    v = _math.ceil(x0 / xt) * xt
    while v <= x1 + 1e-9:
        if abs(v) > 1e-9: g += _t(X(v), min(ay + 20, H - 6), _num(v), 14, '#5d6a86', 600, math=False)
        v += xt
    v = _math.ceil(y0 / yt) * yt
    while v <= y1 + 1e-9:
        if abs(v) > 1e-9: g += _t(ax - 8, Y(v) + 5, _num(v), 14, '#5d6a86', 600, 'end', math=False)
        v += yt
    if x0 <= 0 <= x1 and y0 <= 0 <= y1: g += _t(ax - 8, ay + 18, '0', 14, '#5d6a86', 600, 'end', math=False)

    def dot(x, y, col, lab, anc='start', fs=15, r=6.5):
        dx = 10 if anc == 'start' else -10 if anc == 'end' else 0
        return (f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="{r}" fill="{col}" stroke="#fff" stroke-width="2"/>'
                + (_t(X(x) + dx, Y(y) - 10, lab, fs, col, 800, anc, math=False) if lab else ''))

    # every entry: (slide click, order within the click, sequence, slide html builder, caption, zoom-only)
    E, seq = [], [0]
    def add(nn, pri, html_fn, cap, zo=False):
        seq[0] += 1; E.append(dict(n=nn, pri=pri, s=seq[0], f=html_fn, cap=cap, zo=zo))
    used = set()
    BIG = []          # boxes already taken by labels: the large equations must keep clear of them

    def lbox(x, y, lab, anc, fs=15):
        w = fs * .58 * len(lab) + 4; px = X(x) + (10 if anc == 'start' else -10 if anc == 'end' else 0)
        x_0 = px if anc == 'start' else px - w if anc == 'end' else px - w / 2
        BIG.append((x_0, Y(y) - 10 - fs, x_0 + w, Y(y) - 6))
        BIG.append((X(x) - 8, Y(y) - 8, X(x) + 8, Y(y) + 8))
    for p in pts:
        lbox(p[0], p[1], p[4] if len(p) > 4 else f'({_num(p[0])}, {_num(p[1])})', p[5] if len(p) > 5 else 'start')
    for tr in tris:     # the run and rise labels of a slope triangle
        BIG.append(((X(tr[0]) + X(tr[2])) / 2 - 18, Y(tr[1]) + 4, (X(tr[0]) + X(tr[2])) / 2 + 18, Y(tr[1]) + 24))
        BIG.append((X(tr[2]) + 4, (Y(tr[1]) + Y(tr[3])) / 2 - 12, X(tr[2]) + 40, (Y(tr[1]) + Y(tr[3])) / 2 + 8))
    for p in pts:
        xa, ya, col, k = p[:4]
        lab = p[4] if len(p) > 4 else f'({_num(xa)}, {_num(ya)})'
        anc = p[5] if len(p) > 5 else 'start'
        cap = p[6] if len(p) > 6 else f'הנקודה $({_nm(xa)}, {_nm(ya)})$.'
        for ln in lines:
            m_, b_ = ln['m'], ln['b']
            if abs(xa) < 1e-9 and abs(ya - b_) < 1e-9 and len(p) <= 6:
                cap = f'חיתוך עם ציר $y$: מציבים $x = 0$, ומקבלים $y = {_nm(b_)}$. הנקודה $(0, {_nm(b_)})$.'
            if m_ and abs(ya) < 1e-9 and abs(xa + b_ / m_) < 1e-9 and len(p) <= 6:
                cap = f'חיתוך עם ציר $x$: מציבים $y = 0$, ופותרים: $x = {_nm(xa)}$. הנקודה $({_nm(xa)}, 0)$.'
        used.add((round(xa, 6), round(ya, 6)))
        add(k, 0, (lambda xa=xa, ya=ya, col=col, lab=lab, anc=anc: (dot(xa, ya, col, lab, anc), 'pop')), cap)
    for ln in lines:
        m, b = ln['m'], ln['b']
        col = ln.get('col', '#ff6a4d'); k = ln.get('n', 0)
        es = _eqs(m, b)
        xa, xb = x0, x1
        if m:
            c0, c1 = sorted(((y0 - b) / m, (y1 - b) / m))
            xa, xb = max(x0, c0), min(x1, c1)
        yi = (0, b) if inside(0, b) else None
        xi = (-b / m, 0) if m and inside(-b / m, 0) else None
        if yi and xi and abs(xi[0]) < 1e-9:
            if (0, 0) not in used:
                add(k, 1, (lambda col=col: (dot(0, 0, col, '(0, 0)', 'start'), 'pop')), f'הישר ${es}$ עובר בראשית הצירים, $(0, 0)$.', zo=True)
            yi = xi = None
        if yi and (round(yi[0], 6), round(yi[1], 6)) not in used:
            add(k, 1, (lambda yi=yi, col=col: (dot(*yi, col, f'(0, {_num(yi[1])})', 'start'), 'pop')),
                f'חיתוך עם ציר $y$: מציבים $x = 0$ ב-${es}$, ומקבלים $y = {_nm(b)}$. הנקודה $(0, {_nm(b)})$.', zo=True)
        if xi and (round(xi[0], 6), round(xi[1], 6)) not in used:
            add(k, 1, (lambda xi=xi, col=col: (dot(*xi, col, f'({_num(xi[0])}, 0)', 'start' if xi[0] < (x0 + x1) / 2 else 'end'), 'pop')),
                f'חיתוך עם ציר $x$: מציבים $y = 0$ ב-${es}$, ופותרים: $x = {_nm(-b / m)}$. הנקודה $({_nm(-b / m)}, 0)$.', zo=True)
        if yi: lbox(0, yi[1], f'(0, {_num(yi[1])})', 'start')
        if xi: lbox(xi[0], 0, f'({_num(xi[0])}, 0)', 'start' if xi[0] < (x0 + x1) / 2 else 'end')
        seg = f'<line x1="{X(xa):.1f}" y1="{Y(m * xa + b):.1f}" x2="{X(xb):.1f}" y2="{Y(m * xb + b):.1f}" stroke="{col}" stroke-width="3.2" stroke-linecap="round" pathLength="1"/>'
        small = ''
        if ln.get('lab'):
            lx = ln.get('at', xb - (xb - xa) * .12); ly = m * lx + b
            small = _t(X(lx) + ln.get('dx', 0), Y(ly) + ln.get('dy', -12), ln['lab'], 16, col, 800, ln.get('anchor', 'end'))
        # the large equation for the enlarged view: on the line, at the first spot (along it, above or below) that stays inside
        # the frame and clear of the equations already placed
        wl = 9.6 * len(es) + 6
        bx = by = None
        for t in (.88, .7, .52, .34, .18):
            for side in (-1, 1):
                zx = xa + (xb - xa) * t; px, py = X(zx), Y(m * zx + b) + side * 17 + (5 if side < 0 else 12)
                box = (px - wl / 2, py - 15, px + wl / 2, py + 4)
                if box[0] < L + 2 or box[2] > W - R - 2 or box[1] < T or box[3] > H - B - 2: continue
                if any(not (box[2] < q[0] or q[2] < box[0] or box[3] < q[1] or q[3] < box[1]) for q in BIG): continue
                bx, by = px, py; break
            if bx is not None: break
        if bx is None: bx, by = min(max(X(xb - (xb - xa) * .1), L + wl / 2), W - R - wl / 2), max(Y(m * (xb - (xb - xa) * .1) + b) - 12, T + 16)
        BIG.append((bx - wl / 2, by - 15, bx + wl / 2, by + 4))
        big = (f'<text x="{bx:.1f}" y="{by:.1f}" font-size="17" text-anchor="middle" fill="{col}" font-weight="800" stroke="#fff" stroke-width="5" '
               f'paint-order="stroke" stroke-linejoin="round">{SVM(es.replace(" ", ""), 17)}</text>')
        add(k, 1, (lambda seg=seg, small=small, big=big: (seg, 'draw', small, big)), f'מעבירים את הישר: ${es}$.')
    for tr in tris:
        xa, ya, xb, yb, col, k = tr[:6]
        k2 = tr[6] if len(tr) > 6 else k
        run = (f'<line x1="{X(xa):.1f}" y1="{Y(ya):.1f}" x2="{X(xb):.1f}" y2="{Y(ya):.1f}" stroke="{col}" stroke-width="2.6" stroke-dasharray="6 5"/>'
               + _t((X(xa) + X(xb)) / 2, Y(ya) + (20 if yb > ya else -10), ('+' if xb > xa else '') + _num(xb - xa), 16, col, 800, math=False))
        rise = (f'<line x1="{X(xb):.1f}" y1="{Y(ya):.1f}" x2="{X(xb):.1f}" y2="{Y(yb):.1f}" stroke="{col}" stroke-width="2.6" stroke-dasharray="6 5"/>'
                + _t(X(xb) + 8, (Y(ya) + Y(yb)) / 2 + 5, ('+' if yb > ya else '') + _num(yb - ya), 16, col, 800, 'start', math=False))
        dxv, dyv = xb - xa, yb - ya
        add(k, 2, (lambda run=run: (run, 'fade')), f'צעד ימינה: $x$ גדל ב-{_nm(dxv)}.')
        add(k2, 2, (lambda rise=rise: (rise, 'fade')), f'באותו צעד $y$ {"גדל" if dyv > 0 else "קטן"} ב-{_nm(abs(dyv))}. השיפוע: ${{f|{_nm(dyv)}|{_nm(dxv)}}} = {_nm(dyv / dxv)}$.')
    for xa, ya, m1, m2, k in marks:
        def u(m):
            dx, dy = sx, -m * sy
            r = (dx * dx + dy * dy) ** .5
            return dx / r * 13, dy / r * 13
        (ux, uy), (vx, vy) = u(m1), u(m2)
        if vx < 0: vx, vy = -vx, -vy
        px, py = X(xa), Y(ya)
        mk = f'<path d="M{px + ux:.1f} {py + uy:.1f} L{px + ux + vx:.1f} {py + uy + vy:.1f} L{px + vx:.1f} {py + vy:.1f}" fill="none" stroke="#1b2d55" stroke-width="2"/>'
        add(k, 3, (lambda mk=mk: (mk, 'fade')), f'זווית ישרה: מכפלת השיפועים היא ${_nm(m1)}·({_nm(m2)}) = -1$.')
    for xa, ya, k in guides:
        gd = (f'<line x1="{X(xa):.1f}" y1="{Y(ya):.1f}" x2="{X(xa):.1f}" y2="{ay:.1f}" stroke="#1b2d55" stroke-width="2" stroke-dasharray="5 5"/>'
              f'<line x1="{X(xa):.1f}" y1="{Y(ya):.1f}" x2="{ax:.1f}" y2="{Y(ya):.1f}" stroke="#1b2d55" stroke-width="2" stroke-dasharray="5 5"/>')
        add(k, 4, (lambda gd=gd: (gd, 'fade')), f'מהנקודה אל הצירים: $x = {_nm(xa)}$ על ציר $x$, ו-$y = {_nm(ya)}$ על ציר $y$.')
    parts = [g]
    E.sort(key=lambda e: (e['n'], e['pri'], e['s']))
    for z, e in enumerate(E, 1):
        r = e['f']()
        if len(r) == 4:      # a line: drawn, its small slide label, its large label for the enlarged view
            seg, anim, small, big = r
            parts.append(_gz(e['n'], seg, anim, z, e['cap']) + (_gz(e['n'], small, 'fade', cls='so') if small else '') + ('' if MODE == 'pdf' else _gz(0, big, cls='zo', z=z, cap='')))
        else:
            html_, anim = r
            if e['zo'] and MODE == 'pdf': continue     # the enlarged-view parts stay out of the printed summary
            parts.append(_gz(e['n'] if not e['zo'] else 0, html_, anim, z, e['cap'], cls='zo' if e['zo'] else ''))
    st = f' style="max-width:{mw}px;margin:0 auto"' if mw else ''
    btn = '' if MODE == 'pdf' else '<button class="gzb" type="button" aria-label="הגדלת הגרף">⤢ הגדלה, שלב אחר שלב</button>'
    return f'<div class="diagw plane"{st}>{btn}<svg class="diag" dir="ltr" viewBox="-4 -8 {W + 10} {H + 12}" role="img">{"".join(parts)}</svg></div>'


for _f in ('content_l3a.py', 'content_l3b.py', 'content_l3c.py', 'content_l3h.py'):
    exec(R(_f))

# Home practice, after s-home, by topic; the kick shows the topic.
HOME_T = {'hx-p': 'אחוזים', 'h-p': 'אחוזים', 'h-p2': 'אחוזים',
          'hx-f': 'פונקציות', 'h-f': 'פונקציות',
          'hx-l': 'משוואת הישר', 'h-l': 'משוואת הישר', 'h-l2': 'משוואת הישר',
          'h-pp': 'מקבילים ומאונכים',
          'hx-i': 'נקודות חיתוך', 'h-i': 'נקודות חיתוך', 'hw-i': 'נקודות חיתוך'}
HOME = list(HOME_T)
_by = {x['id']: x for x in SL}
assert all(k in _by for k in HOME), [k for k in HOME if k not in _by]
SL[:] = [x for x in SL if x['id'] not in HOME]
_at = next(i for i, x in enumerate(SL) if x['id'] == 's-home') + 1
for _j, _k in enumerate(HOME):
    _x = _by[_k]
    _x['part'] = 5
    _x['kick'] = 'חלק 5 · תרגול עצמי · ' + HOME_T[_k]
    SL.insert(_at + _j, _x)

# The purpose of every slide, shown beside the part label.
GOAL = {
 's-recap': 'להיזכר בטכניקות של מפגש 2 שנשתמש בהן היום', 's-recap-try': 'לוודא שהטכניקות של מפגש 2 זמינות', 's-role': 'לדעת מה כל נושא משרת בהמשך', 's-route': 'לראות את הדרך כולה',
 'pc-def': 'להבין מהו אחוז, ולחשב אחוז מסכום', 'pc-of': 'לחשב אחוז מסכום, בכמה סכומים', 'pc-up': 'להבין מאיפה בא מקדם השינוי', 'pc-fac': 'לתרגם עלייה או ירידה למקדם',
 'pc-two': 'לחשב שני שינויים ברצף', 'pc-mc': 'לגלות למה אחוזים לא מתבטלים זה בזה', 'pc-change': 'למדוד בכמה אחוזים השתנה מחיר', 'pc-try': 'לתרגל שיעור שינוי, בעלייה ובירידה',
 'pc-back': 'למצוא מחיר מקורי בעזרת משוואה', 'pc-btry': 'לפתור לבד: מחיר מקורי אחרי שני שינויים',
 'f-story': 'לראות קשר שבו כל מספר נותן מספר אחד', 'f-def': 'להכיר את המילה פונקציה ואת הסימון f(x)', 'f-try': 'להציב בפונקציה, ולחזור ממנה למשוואה', 'f-is': 'להבחין בין פונקציה למה שאינו פונקציה',
 'f-domain': 'למצוא אילו מספרים אסור להציב', 'f-range': 'להבין מה הפונקציה יכולה לתת', 'f-dtry': 'לתרגל תחום הגדרה', 'f-rmc': 'לבדוק שהטווח ברור',
 'l-story': 'לראות שהמונית היא קו ישר, ולקרוא ממנו שני מספרים', 'l-def': 'להכיר את שני המספרים שקובעים קו ישר: m ו-n', 'l-read': 'לקרוא שיפוע ו-n ממשוואה',
 'l-axes': 'לשרטט ישר בעזרת החיתוך עם הצירים', 'l-slope': 'לחשב שיפוע משתי נקודות', 'l-two': 'למצוא משוואת ישר משתי נקודות, בארבעה שלבים', 'l-try': 'לתרגל משוואת ישר משתי נקודות',
 'l-par': 'למצוא ישר מקביל דרך נקודה', 'l-perp': 'למצוא ישר מאונך דרך נקודה', 'l-sort': 'לזהות מקבילים ומאונכים לפי השיפוע', 'l-try2': 'לתרגל ישרים מקבילים ומאונכים',
 'i-story': 'למצוא נקודת חיתוך בשיטת ההצבה', 'i-try': 'לתרגל נקודת חיתוך',
 's-rules': 'כל הכללים במקום אחד, לחזרה ולתרגול', 's-split': 'לדעת מה עושים בבית, ובאיזה סדר', 'x-1': 'לבדוק לבד: אחוזים מסיפור', 'x-2': 'לבדוק לבד: נקודת איזון כנקודת חיתוך', 'x-3': 'לבדוק לבד: קו ישר מסיפור',
 's-home': 'לבחור נושא לתרגול', 'hx-p': 'לזהות אחוז שנלקח מהמחיר הלא נכון', 'h-p': 'לתרגל אחוזים, מהקל אל הקשה', 'h-p2': 'לתרגל שינויים ברצף ומחיר מקורי',
 'hx-f': 'לזהות סימן שגוי בהצבה של מספר שלילי', 'h-f': 'לתרגל הצבה, תחום וטווח', 'hx-l': 'לזהות שיפוע שחושב הפוך', 'h-l': 'לתרגל משוואת ישר משתי נקודות', 'h-l2': 'לתרגל חיתוך עם הצירים',
 'h-pp': 'לתרגל מקבילים ומאונכים', 'hx-i': 'לזהות סימן שלא התהפך בהעברת אגף', 'h-i': 'לתרגל נקודות חיתוך', 'hw-i': 'לפתור בעיה מילולית בעזרת נקודת חיתוך'}
for _s in SL:
    if _s['kind'] == 'opener': continue
    _s['goal'] = 'לעצור, ולוודא שהעיקר ברור לפני שממשיכים' if _s['id'].startswith('s-sum') else GOAL[_s['id']]
assert not set(GOAL) - {x['id'] for x in SL}, set(GOAL) - {x['id'] for x in SL}
