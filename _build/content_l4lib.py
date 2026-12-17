# Meeting 4 on. Written after Shay's review of 10.12.2026: "the graphs are not clear; the enlarge button only blows them up
# and does not show which graph a step belongs to, and why; the students' activities are not good enough; the build-up is
# not gradual enough for a weak class". What is here:
#   GX       the clear plane: large, one colour per object, every line with its equation on a label that sits on the line
#            and again in a legend under the graph. Its enlarged view (graph_l4.js) lists the steps beside the graph, lights
#            up the object of the current step, dims the rest, and says why.
#   PLOTQ    hands-on: click the plane where a point is.          TABLINE  fill a table of values: each right value puts a
#   LAB      hands-on: change m and n, and watch the line.                 point on the plane, and the last one draws the line.
#   DRAWQ    hands-on: draw a line by clicking two of its points. GMATCH   one line per small plane: which equation is it?
#   CELLT    a table of typed answers with free labels (the engine of FILLT).
# Numbers and math only inside the SVG: Hebrew sits in the legend, the captions and the panels.
import json as _json

_NAVY, _CORAL, _TEAL, _PURP, _GOLD, _GREY = '#1b2d55', '#e0533a', '#087469', '#4f33c9', '#a86703', '#8a93aa'
_GRN, _ORG = '#22741f', '#b5600b'      # point 1 and point 2, as in the board maps
_BLUE = '#1f56b3'                      # the slope, as in the board maps (the y-intercept is green)
_GXN = [0]


def LN(m, n, col=_CORAL, lab=None, k=0, t=None, c=None, at=None, note=None, z=True, w=3.8, dash=False, leg=True, ring=True, lk=None):
    """A line y = mx + n. lab: None = its equation, '' = no label, or another text (a number, in a quiz). at: the x of the
    label. note: Hebrew beside the equation in the legend (a line without a note is named on the line only). lk: the click at
    which the label appears, when the line itself is there earlier. t, c: title and caption of its step in the enlarged view."""
    return dict(kind='line', m=m, n=n, col=col, lab=lab, k=k, t=t, c=c, at=at, note=note, z=z, w=w, dash=dash, leg=leg, ring=ring, lk=k if lk is None else lk)


def _par_eqs(a, b, c):
    """y = ax² + bx + c as plain math."""
    out = 'y = ' + ('' if a == 1 else '-' if a == -1 else _nm(a)) + 'x^2'
    if b: out += (' + ' if b > 0 else ' - ') + ('' if abs(b) == 1 else _nm(abs(b))) + 'x'
    if c: out += (' + ' if c > 0 else ' - ') + _nm(abs(c))
    return out


def PAR(a, b, c, col=_CORAL, lab=None, k=0, t=None, cap=None, at=None, note=None, z=True, w=3.8, xr=None, lk=None):
    """A parabola y = ax² + bx + c (meeting 5 on). xr: draw only that part of it (a rising or a falling part). The rest is like LN."""
    return dict(kind='par', a=a, b=b, c_=c, col=col, lab=lab, k=k, t=t, c=cap, at=at, note=note, z=z, w=w, dash=False, leg=True, ring=False, xr=xr, lk=k if lk is None else lk)


def _parcap(a, b, c):
    xv = -b / (2 * a)
    return (f'$a = {_nm(a)}$, ' + ('חיובי: הפרבולה ישרה, ״מחייכת״.' if a > 0 else 'שלילי: הפרבולה הפוכה, ״בוכה״.')
            + f' הקודקוד שלה ב-$({_nm(round(xv, 4))}, {_nm(round(a * xv * xv + b * xv + c, 4))})$.')


def PT(x, y, col=_NAVY, lab=None, k=0, t=None, c=None, anc='ne', z=True, r=7, d=11):
    """A point. lab: None = its coordinates, '' = none. anc: where the label sits (ne, nw, se, sw, n, s, e, w). d: how far
    from the point (more, for a point right beside an axis)."""
    return dict(kind='pt', x=x, y=y, col=col, lab=lab, k=k, t=t, c=c, anc=anc, z=z, r=r, d=d)


def STAIR(x1, y1, x2, y2, col=_TEAL, k=0, k2=None, t=None, c=None, t2=None, c2=None, z=True, lab=True):
    """One stair of the slope: the run from (x1, y1) to the right, then the rise to (x2, y2). Two steps: k, then k2."""
    return dict(kind='stair', x1=x1, y1=y1, x2=x2, y2=y2, col=col, k=k, k2=k if k2 is None else k2, t=t, c=c, t2=t2, c2=c2, z=z, lab=lab)


def WALK(x1, y1, x2, y2, col=_CORAL, k=0, lab=None, t=None, c=None, z=True):
    """An arrow along the grid: the walk to a point (so many steps right, so many up)."""
    return dict(kind='walk', x1=x1, y1=y1, x2=x2, y2=y2, col=col, k=k, lab=lab, t=t, c=c, z=z)


def GUIDE(x, y, k=0, col=_NAVY, t=None, c=None, z=True):
    """Dashed drops from a point to both axes, with its two values marked on the axes."""
    return dict(kind='guide', x=x, y=y, col=col, k=k, t=t, c=c, z=z)


def ANG(x, y, m1, m2, k=0, t=None, c=None, z=True):
    """The right angle mark between two lines that meet at (x, y)."""
    return dict(kind='ang', x=x, y=y, m1=m1, m2=m2, col=_NAVY, k=k, t=t, c=c, z=z)


def _walkw(v, pos, neg):
    if abs(v) < 1e-9: return None
    return f'{_nm(abs(v))} {pos if v > 0 else neg}'


def _way(x, y):
    """The walk to (x, y), in words: 3 ימינה, ואז 2 למעלה."""
    a, b = _walkw(x, 'ימינה', 'שמאלה'), _walkw(y, 'למעלה', 'למטה')
    if a and b: return f'{a}, ואז {b}'
    if a: return f'{a}, ונשארים על ציר $x$'
    if b: return f'נשארים על ציר $y$, ו-{b}'
    return 'ראשית הצירים'


def _line_cap(m, n):
    if m > 0: a = f'השיפוע ${_nm(m)}$: על כל צעד ימינה, הישר עולה ב-${_nm(m)}$.'
    elif m < 0: a = f'השיפוע ${_nm(m)}$: על כל צעד ימינה, הישר יורד ב-${_nm(-m)}$.'
    else: a = 'השיפוע 0: הישר אופקי.'
    return a + f' החותך ${_nm(n)}$: הישר חותך את ציר $y$ בנקודה $(0, {_nm(n)})$.'


def _plain(svg_text):
    return _html.unescape(re.sub('<[^>]+>', '', svg_text)).replace('​', '')


def GX(xr, yr, items=(), W=480, H=None, xs=1, ys=1, xt=None, yt=None, eq=False, legend=True, q='', summ='', zoom=True, live=False, cls='', gid=None, L=None, mw=None, extra=''):
    """The clear plane. items: LN, PT, STAIR, WALK, GUIDE, ANG, in drawing order; k is the slide click that reveals an item
    (0: there from the start). W is also the width the plane is shown at, so the type inside is read 1:1.
    q: one line of context shown in the enlarged view (the question). summ: the caption of its last state, the whole picture.
    live: a plane the student clicks (no enlarged view, an empty layer .lv for what the script draws)."""
    L = L or 44; R, T, B = 26, 24, 34
    x0, x1 = xr; y0, y1 = yr
    if eq: H = int(round(T + B + (W - L - R) * (y1 - y0) / (x1 - x0)))
    elif H is None: H = int(round(W * .74))
    sx = (W - L - R) / (x1 - x0); sy = (H - T - B) / (y1 - y0)
    X = lambda v: L + (v - x0) * sx
    Y = lambda v: T + (y1 - v) * sy
    xt, yt = xt or xs, yt or ys
    g = f'<rect x="{L}" y="{T}" width="{W - L - R}" height="{H - T - B}" fill="#fffefa"/>'
    v = _math.ceil(x0 / xs - 1e-9) * xs
    while v <= x1 + 1e-9:
        g += f'<line x1="{X(v):.1f}" y1="{T}" x2="{X(v):.1f}" y2="{H - B}" stroke="#e6dfd0" stroke-width="1.2"/>'; v += xs
    v = _math.ceil(y0 / ys - 1e-9) * ys
    while v <= y1 + 1e-9:
        g += f'<line x1="{L}" y1="{Y(v):.1f}" x2="{W - R}" y2="{Y(v):.1f}" stroke="#e6dfd0" stroke-width="1.2"/>'; v += ys
    ay = Y(0) if y0 <= 0 <= y1 else Y(y0)
    ax = X(0) if x0 <= 0 <= x1 else X(x0)
    g += (f'<line x1="{L - 6}" y1="{ay:.1f}" x2="{W - R + 8}" y2="{ay:.1f}" stroke="{_NAVY}" stroke-width="2.4"/>'
          f'<polygon points="{W - R + 16},{ay:.1f} {W - R + 5},{ay - 5.5:.1f} {W - R + 5},{ay + 5.5:.1f}" fill="{_NAVY}"/>'
          f'<line x1="{ax:.1f}" y1="{H - B + 6}" x2="{ax:.1f}" y2="{T - 8}" stroke="{_NAVY}" stroke-width="2.4"/>'
          f'<polygon points="{ax:.1f},{T - 16} {ax - 5.5:.1f},{T - 5} {ax + 5.5:.1f},{T - 5}" fill="{_NAVY}"/>'
          + _t(W - R + 10, ay - 12, 'x', 19, _NAVY) + _t(ax + 15, T - 4, 'y', 19, _NAVY))
    tk = ''; TAKEN = []
    v = _math.ceil(x0 / xt - 1e-9) * xt
    while v <= x1 + 1e-9:
        if abs(v) > 1e-9:
            tk += f'<text class="hal tk" x="{X(v):.1f}" y="{min(ay + 21, H - 8):.1f}" font-size="15.5" text-anchor="middle" fill="#5d6a86" font-weight="600">{_num(v)}</text>'
            _w = 4.6 * len(_num(v)) + 3; TAKEN.append((X(v) - _w, min(ay + 21, H - 8) - 12, X(v) + _w, min(ay + 21, H - 8) + 2))
        v += xt
    v = _math.ceil(y0 / yt - 1e-9) * yt
    while v <= y1 + 1e-9:
        if abs(v) > 1e-9:
            tk += f'<text class="hal tk" x="{ax - 9:.1f}" y="{Y(v) + 5.5:.1f}" font-size="15.5" text-anchor="end" fill="#5d6a86" font-weight="600">{_num(v)}</text>'
            TAKEN.append((ax - 9 - 9.2 * len(_num(v)) - 2, Y(v) - 7, ax - 9, Y(v) + 7))
        v += yt
    if x0 <= 0 <= x1 and y0 <= 0 <= y1: tk += f'<text class="hal tk" x="{ax - 9:.1f}" y="{ay + 20:.1f}" font-size="15.5" text-anchor="end" fill="#5d6a86" font-weight="600">0</text>'
    g += tk
    inx = lambda bx: bx[0] >= L - 2 and bx[2] <= W - 4 and bx[1] >= 2 and bx[3] <= H - B + 2
    hit = lambda a, b_, pad=3: not (a[2] + pad < b_[0] or b_[2] + pad < a[0] or a[3] + pad < b_[1] or b_[3] + pad < a[1])
    LINES = [it for it in items if it['kind'] == 'line']
    PARS = [it for it in items if it['kind'] == 'par']
    fy = lambda it, x: it['a'] * x * x + it['b'] * x + it['c_'] if it['kind'] == 'par' else it['m'] * x + it['n']

    def lab_at(px, py, s, col, anc, fs=17, dist=11):
        w = fs * .57 * len(s) + 2
        if anc in ('ne', 'se', 'e'): xa, ta = px + dist, 'start'
        elif anc in ('nw', 'sw', 'w'): xa, ta = px - dist, 'end'
        else: xa, ta = px, 'middle'
        ya = py - dist if anc in ('ne', 'nw') else py + dist + fs * .78 if anc in ('se', 'sw') else py - dist - 3 if anc == 'n' else py + dist + fs * .86 if anc == 's' else py + fs * .34
        bx0 = xa if ta == 'start' else xa - w if ta == 'end' else xa - w / 2
        return (f'<text class="hal" x="{xa:.1f}" y="{ya:.1f}" font-size="{fs}" text-anchor="{ta}" fill="{col}" font-weight="800">{_html.escape(s)}</text>', (bx0, ya - fs * .8, bx0 + w, ya + 3))

    def crosses(bx, skip=None, pad=2):
        """How many lines run through a box."""
        c_ = 0
        for o in LINES:
            if o is skip: continue
            ya_, yb_ = (Y(o['m'] * ((xx - L) / sx + x0) + o['n']) for xx in (bx[0], bx[2]))
            if min(ya_, yb_) <= bx[3] + pad and max(ya_, yb_) >= bx[1] - pad: c_ += 1
        for o in PARS:
            if o is skip: continue
            ys_ = [Y(fy(o, (bx[0] + (bx[2] - bx[0]) * j_ / 8 - L) / sx + x0)) for j_ in range(9)]
            if any(min(p_, q_) <= bx[3] + pad and max(p_, q_) >= bx[1] - pad for p_, q_ in zip(ys_, ys_[1:])): c_ += 1
        return c_

    def lab_auto(px, py, s, col, anc, fs=17, dist=11):
        """The label of a point: the asked corner, unless another one is clearer (inside the frame, off the other labels,
        off the lines, off the axes)."""
        best = None
        for i_, a in enumerate([anc] + [a for a in ('ne', 'nw', 'se', 'sw', 'n', 's', 'e', 'w') if a != anc]):
            h, bx = lab_at(px, py, s, col, a, fs, dist)
            sc_ = ((0 if inx(bx) else 200) + 60 * sum(hit(bx, q_, 1) for q_ in TAKEN) + 30 * crosses(bx)
                   + 12 * ((bx[1] < ay < bx[3]) + (bx[0] < ax < bx[2])) + i_)
            if best is None or sc_ < best[0]: best = (sc_, h, bx)
        TAKEN.append(best[2]); return best[1]

    def seg_ends(m, n):
        xa, xb = x0, x1
        if m:
            c0, c1 = sorted(((y0 - n) / m, (y1 - n) / m)); xa, xb = max(x0, c0), min(x1, c1)
        return xa, xb

    def par_ends(it):
        """The part of a parabola that is inside the frame (its vertex must be inside, or beyond the open side)."""
        a, b, c = it['a'], it['b'], it['c_']
        far = y1 if a > 0 else y0
        d = b * b - 4 * a * (c - far); assert d > 0, ('the parabola is outside the plane', it)
        r_ = sorted(((-b - d ** .5) / (2 * a), (-b + d ** .5) / (2 * a)))
        xa, xb = max(x0, r_[0]), min(x1, r_[1])
        if it['xr']: xa, xb = max(xa, it['xr'][0]), min(xb, it['xr'][1])
        for v_ in (xa, xb, min(max(-b / (2 * a), xa), xb)): assert y0 - 1e-6 <= fy(it, v_) <= y1 + 1e-6, ('a parabola leaves the plane', it, v_)
        return xa, xb

    def par_path(it):
        xa, xb = par_ends(it); ya, yb = fy(it, xa), fy(it, xb)
        yc = ya + (2 * it['a'] * xa + it['b']) * (xb - xa) / 2      # a parabola is exactly one quadratic Bezier curve
        return f'M{X(xa):.1f} {Y(ya):.1f} Q{X((xa + xb) / 2):.1f} {Y(yc):.1f} {X(xb):.1f} {Y(yb):.1f}'

    # the labels of the stairs and of the walks sit in fixed places: they are taken first. Then every point and its label,
    # so the labels of the lines keep clear of all of them.
    pre = {}
    for it in items:
        if it['kind'] == 'stair' and it['lab']:
            xm, ym = (X(it['x1']) + X(it['x2'])) / 2, (Y(it['y1']) + Y(it['y2'])) / 2
            up_ = it['y2'] > it['y1']
            TAKEN.append((xm - 16, Y(it['y1']) + (6 if up_ else -24), xm + 16, Y(it['y1']) + (24 if up_ else -6)))
            TAKEN.append((X(it['x2']) + 6, ym - 10, X(it['x2']) + 40, ym + 9))
        if it['kind'] == 'walk':
            pa_, pb_ = (X(it['x1']), Y(it['y1'])), (X(it['x2']), Y(it['y2']))
            lx_, ly_ = ((pa_[0] + pb_[0]) / 2, pa_[1] - 11) if it['y1'] == it['y2'] else (pb_[0] + 10, (pa_[1] + pb_[1]) / 2 + 6)
            TAKEN.append((lx_ - 12, ly_ - 16, lx_ + 12, ly_ + 3))
    for i, it in enumerate(items):
        if it['kind'] == 'pt':
            lab = it['lab'] if it['lab'] is not None else f'({_num(it["x"])}, {_num(it["y"])})'
            pre[i] = lab_auto(X(it['x']), Y(it['y']), lab, it['col'], it['anc'], dist=it['d']) if lab else ''
    for it in items:
        if it['kind'] == 'pt': TAKEN.append((X(it['x']) - 9, Y(it['y']) - 9, X(it['x']) + 9, Y(it['y']) + 9))

    def pill(it):
        col = it['col']
        s = (_par_eqs(it['a'], it['b'], it['c_']) if it['kind'] == 'par' else _eqs(it['m'], it['n'])) if it['lab'] is None else it['lab']
        if not s: return ''
        fs = 17
        body = SVM(s, fs) if re.search('[a-z=]', s) else _html.escape(s.replace('-', '−'))
        w = fs * .56 * len(_plain(body)) + 20; h = fs + 12
        xa, xb = par_ends(it) if it['kind'] == 'par' else seg_ends(it['m'], it['n'])
        cands = [it['at']] if it['at'] is not None else [xa + (xb - xa) * t for t in (.78, .66, .5, .34, .22, .88, .12)]
        best = None
        for i_, cx_ in enumerate(cands):
            cx, cy = X(cx_), Y(fy(it, cx_))
            cx = min(max(cx, L + w / 2 + 2), W - R - w / 2 + 14); cy = min(max(cy, T + h / 2 - 8), H - B - h / 2 + 4)
            bx = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
            sc_ = 60 * sum(hit(bx, q_, 3) for q_ in TAKEN) + 30 * crosses(bx, it, 4) + 6 * ((bx[1] < ay < bx[3]) + (bx[0] < ax < bx[2])) + i_
            if best is None or sc_ < best[0]: best = (sc_, cx, cy, bx)
        _, cx, cy, bx = best
        TAKEN.append(bx)
        return (f'<rect x="{bx[0]:.1f}" y="{bx[1]:.1f}" width="{w:.1f}" height="{h}" rx="9" fill="#fff" stroke="{col}" stroke-width="1.8"/>'
                f'<text x="{cx:.1f}" y="{cy + fs * .36:.1f}" font-size="{fs}" text-anchor="middle" fill="{col}" font-weight="800">{body}</text>')

    # every entry: slide click, the pieces [(svg, animation, only in the enlarged view)], the title and caption of its step
    E = []
    def add(k, pieces, t, c, col, mk, z=True):
        E.append(dict(k=k, s=len(E), pieces=pieces, t=t, c=c, col=col, mk=mk, z=z))
    for i, it in enumerate(items):
        kd, col, k = it['kind'], it['col'], it['k']
        if kd == 'pt':
            px, py = X(it['x']), Y(it['y'])
            nm = it['lab'] if it['lab'] and not it['lab'].startswith('(') else ''
            nm = nm.split(' ')[0] if nm else ''
            t = it['t'] or (f'הנקודה ${nm} = ({_nm(it["x"])}, {_nm(it["y"])})$' if nm else f'הנקודה $({_nm(it["x"])}, {_nm(it["y"])})$')
            c = it['c'] or f'מראשית הצירים: {_way(it["x"], it["y"])}.'
            add(k, [(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{it["r"]}" fill="{col}" stroke="#fff" stroke-width="2.4"/>' + pre[i], 'pop', False)], t, c, col, 'pt', it['z'])
        elif kd == 'line':
            m, n = it['m'], it['n']
            xa, xb = seg_ends(m, n)
            dash = ' stroke-dasharray="9 7"' if it['dash'] else ' pathLength="1"'
            seg = f'<line x1="{X(xa):.1f}" y1="{Y(m * xa + n):.1f}" x2="{X(xb):.1f}" y2="{Y(m * xb + n):.1f}" stroke="{col}" stroke-width="{it["w"]}" stroke-linecap="round"{dash}/>'
            pieces = [(seg, 'fade' if it['dash'] else 'draw', False)]
            pl = pill(it)
            if pl: pieces.append((pl, 'fade', False, it['lk']))
            if it['ring'] and y0 <= n <= y1 and x0 <= 0 <= x1:
                pieces.append((f'<circle cx="{X(0):.1f}" cy="{Y(n):.1f}" r="9" fill="none" stroke="{col}" stroke-width="3"/>', 'fade', True))
            es = _eqs(m, n)
            add(k, pieces, it['t'] or f'הישר ${es}$', it['c'] or _line_cap(m, n), col, 'ln', it['z'])
        elif kd == 'par':
            pieces = [(f'<path d="{par_path(it)}" fill="none" stroke="{col}" stroke-width="{it["w"]}" stroke-linecap="round" pathLength="1"/>', 'draw', False)]
            pl = pill(it)
            if pl: pieces.append((pl, 'fade', False, it['lk']))
            add(k, pieces, it['t'] or f'הפרבולה ${_par_eqs(it["a"], it["b"], it["c_"])}$', it['c'] or _parcap(it['a'], it['b'], it['c_']), col, 'ln', it['z'])
        elif kd == 'stair':
            xa, ya, xb, yb = it['x1'], it['y1'], it['x2'], it['y2']
            up = yb > ya
            run = (f'<line x1="{X(xa):.1f}" y1="{Y(ya):.1f}" x2="{X(xb):.1f}" y2="{Y(ya):.1f}" stroke="{col}" stroke-width="3" stroke-dasharray="7 5"/>'
                   f'<text class="hal" x="{(X(xa) + X(xb)) / 2:.1f}" y="{Y(ya) + (21 if up else -9):.1f}" font-size="17" text-anchor="middle" fill="{col}" font-weight="800">+{_num(xb - xa)}</text>')
            rise = (f'<line x1="{X(xb):.1f}" y1="{Y(ya):.1f}" x2="{X(xb):.1f}" y2="{Y(yb):.1f}" stroke="{col}" stroke-width="3" stroke-dasharray="7 5"/>'
                    f'<text class="hal" x="{X(xb) + 8:.1f}" y="{(Y(ya) + Y(yb)) / 2 + 6:.1f}" font-size="17" text-anchor="start" fill="{col}" font-weight="800">{"+" if up else "−"}{_num(abs(yb - ya))}</text>')
            if not it['lab']: run, rise = run.split('<text')[0], rise.split('<text')[0]
            dxv, dyv = xb - xa, yb - ya
            add(k, [(run, 'fade', False)], it['t'] or f'צעד ימינה: ${_nm(dxv)}$', it['c'] or f'הולכים ימינה: $x$ גדל ב-{_nm(dxv)}.', col, 'st', it['z'])
            add(it['k2'], [(rise, 'fade', False)], it['t2'] or f'{"עלייה" if up else "ירידה"}: ${_nm(abs(dyv))}$',
                it['c2'] or f'באותו צעד $y$ {"גדל" if up else "קטן"} ב-{_nm(abs(dyv))}. השיפוע: ${{f|{_nm(dyv)}|{_nm(dxv)}}} = {_nm(dyv / dxv)}$.', col, 'st', it['z'])
        elif kd == 'walk':
            xa, ya, xb, yb = it['x1'], it['y1'], it['x2'], it['y2']
            pa, pb = (X(xa), Y(ya)), (X(xb), Y(yb))
            d = ((pb[0] - pa[0]) ** 2 + (pb[1] - pa[1]) ** 2) ** .5
            ux, uy = (pb[0] - pa[0]) / d, (pb[1] - pa[1]) / d
            tip = (pb[0] - ux * 3, pb[1] - uy * 3); base = (pb[0] - ux * 15, pb[1] - uy * 15)
            arrow = (f'<line x1="{pa[0]:.1f}" y1="{pa[1]:.1f}" x2="{base[0]:.1f}" y2="{base[1]:.1f}" stroke="{col}" stroke-width="5" stroke-linecap="round"/>'
                     f'<polygon points="{tip[0]:.1f},{tip[1]:.1f} {base[0] - uy * 7:.1f},{base[1] + ux * 7:.1f} {base[0] + uy * 7:.1f},{base[1] - ux * 7:.1f}" fill="{col}"/>')
            lab = it['lab'] if it['lab'] is not None else _num(abs(xb - xa) if ya == yb else abs(yb - ya))
            horiz = ya == yb
            lx, ly = ((pa[0] + pb[0]) / 2, pa[1] - 11) if horiz else (pb[0] + 10, (pa[1] + pb[1]) / 2 + 6)
            arrow += f'<text class="hal" x="{lx:.1f}" y="{ly:.1f}" font-size="18" text-anchor="{"middle" if horiz else "start"}" fill="{col}" font-weight="800">{_html.escape(lab)}</text>'
            way = (_walkw(xb - xa, 'ימינה', 'שמאלה') if horiz else _walkw(yb - ya, 'למעלה', 'למטה'))
            add(k, [(arrow, 'fade', False)], it['t'] or way, it['c'] or (f'קודם $x$: {way}.' if horiz else f'אחר כך $y$: {way}.'), col, 'st', it['z'])
        elif kd == 'guide':
            xa, ya = it['x'], it['y']
            gd = (f'<line x1="{X(xa):.1f}" y1="{Y(ya):.1f}" x2="{X(xa):.1f}" y2="{ay:.1f}" stroke="{col}" stroke-width="2.2" stroke-dasharray="6 5"/>'
                  f'<line x1="{X(xa):.1f}" y1="{Y(ya):.1f}" x2="{ax:.1f}" y2="{Y(ya):.1f}" stroke="{col}" stroke-width="2.2" stroke-dasharray="6 5"/>')
            for (cx, cy, val, anc_) in ((X(xa), min(ay + 21, H - 8), xa, 'middle'), (ax - 9, Y(ya) + 5.5, ya, 'end')):
                s_ = _num(val); w_ = 9.5 * len(s_) + 10
                rx_ = cx - w_ / 2 if anc_ == 'middle' else cx - w_ + 5
                gd += (f'<rect x="{rx_:.1f}" y="{cy - 16:.1f}" width="{w_:.1f}" height="21" rx="6" fill="#ffe89a" stroke="#e8b20c" stroke-width="1.2"/>'
                       f'<text x="{cx:.1f}" y="{cy:.1f}" font-size="15.5" text-anchor="{anc_}" fill="{_NAVY}" font-weight="800">{s_}</text>')
            add(k, [(gd, 'fade', False)], it['t'] or f'$x = {_nm(xa)}$, $y = {_nm(ya)}$', it['c'] or f'מהנקודה אל הצירים: $x = {_nm(xa)}$ על ציר $x$, ו-$y = {_nm(ya)}$ על ציר $y$.', col, 'st', it['z'])
        elif kd == 'ang':
            def u(m_):
                dx, dy = sx, -m_ * sy
                r_ = (dx * dx + dy * dy) ** .5
                return dx / r_ * 15, dy / r_ * 15
            (ux, uy), (vx, vy) = u(it['m1']), u(it['m2'])
            if vx < 0: vx, vy = -vx, -vy
            px, py = X(it['x']), Y(it['y'])
            mk = f'<path d="M{px + ux:.1f} {py + uy:.1f} L{px + ux + vx:.1f} {py + uy + vy:.1f} L{px + vx:.1f} {py + vy:.1f}" fill="none" stroke="{col}" stroke-width="2.4"/>'
            add(k, [(mk, 'fade', False)], it['t'] or 'זווית ישרה', it['c'] or f'הישרים נפגשים בזווית ישרה. מכפלת השיפועים: ${_nm(it["m1"])}·({_nm(it["m2"])}) = -1$.', col, 'st', it['z'])
    E.sort(key=lambda e: (e['k'], e['s']))
    parts, z = [g], 0
    for e in E:
        if e['z']: z += 1
        for j, pc in enumerate(e['pieces']):
            svg, anim, zo = pc[:3]
            kk = pc[3] if len(pc) > 3 else e['k']
            if zo and (MODE == 'pdf' or not zoom or live): continue
            cl = ['gi']
            if kk and not zo: cl += ['st', f'an-{anim}']
            if zo: cl.append('zo')
            at = f' data-n="{kk * 10}"' if kk and not zo else ''
            if MODE != 'pdf' and (e['z'] or z):
                # an object that has no step of its own (a second, unlabelled stair) joins the step before it
                at += f' data-z="{z}" data-an="{anim}"'
                if j == 0 and e['z']: at += f' data-zt="{_html.escape(TX(e["t"]), quote=True)}" data-zc="{_html.escape(TX(e["c"]), quote=True)}" data-col="{e["col"]}" data-mk="{e["mk"]}"'
            parts.append(f'<g class="{" ".join(cl)}"{at} style="color:{e["col"]}">{svg}</g>')
    if live: parts.append('<g class="lv"></g>')
    if extra: parts.append(extra)
    leg = ''
    if legend:
        ls = [it for it in items if it['kind'] in ('line', 'par') and it['leg'] and it['lab'] is None and it['note']]
        if ls:
            leg = '<div class="gx-leg">' + ''.join(
                f'<span class="lg1{" st an-fade" if it["lk"] else ""}"{(" data-n=" + chr(34) + str(it["lk"] * 10) + chr(34)) if it["lk"] else ""}><i class="sw" style="background:{it["col"]}"></i>{TX("$" + (_par_eqs(it["a"], it["b"], it["c_"]) if it["kind"] == "par" else _eqs(it["m"], it["n"])) + "$")}'
                + f'<em>{TX(it["note"])}</em></span>' for it in ls) + '</div>'
    sc = dict(x0=x0, x1=x1, y0=y0, y1=y1, L=L, T=T, sx=round(sx, 4), sy=round(sy, 4), W=W, H=H)
    svg = (f'<svg class="gx diag" dir="ltr" viewBox="0 0 {W} {H}" role="img" data-s="{_html.escape(_json.dumps(sc), quote=True)}">{"".join(parts)}</svg>')
    if MODE == 'pdf':
        return f'<div class="diagw gxw" style="max-width:{mw or W}px;margin:0 auto">{svg}{leg}</div>'
    _GXN[0] += 1
    gid = gid or f'gx{_GXN[0]}'
    btn = '<button class="gxz" type="button" aria-label="הגדלת הגרף, עם הסבר">⤢ הגדלה והסבר, שלב אחר שלב</button>' if zoom and not live and z else ''
    da = (f' data-q="{_html.escape(TX(q), quote=True)}"' if q else '') + (f' data-sum="{_html.escape(TX(summ), quote=True)}"' if summ else '')
    return f'<div class="gxw{" live" if live else ""}{" zoomable" if btn else ""} {cls}" id="{gid}"{da} style="max-width:{mw or W}px">{btn}{svg}{leg}</div>'


# ---------------------------------------------------------------- typed tables with free labels
def CELLT(qid, head, rows, w='', idle='מלאו את התאים ולחצו ״בדיקה״.', cls='', wrap=True, show=True):
    """A table of typed answers. A cell is text (TX), or ('?', answer, hint) for a box. wrap=False returns the table and the
    bar without the host, for an activity that puts a plane inside the same host (TABLINE)."""
    ans = [strip(c[1]) for r in rows for c in r if isinstance(c, tuple)]
    if MODE == 'pdf':
        return TABLE(head, [[(f'${c[1]}$' if isinstance(c, tuple) else c) for c in r] for r in rows])
    hd = ''.join(f'<th>{TX(x)}</th>' for x in head)
    b = ''
    for r in rows:
        b += '<tr>' + ''.join(
            (f'<td><input class="ex" dir="ltr" autocomplete="off" spellcheck="false" data-a="{strip(c[1])}" data-form="num" data-h="{_html.escape(TX(c[2]), quote=True)}" aria-label="תשובה"></td>'
             if isinstance(c, tuple) else f'<td>{TX(c)}</td>') for c in r) + '</tr>'
    inner = (f'<table class="ctab ctf">{("<tr>" + hd + "</tr>") if head else ""}{b}</table><div class="fbbar">{idle}</div>{_cellbar(show)}')
    if not wrap: return inner, ans
    MAN.append(dict(kind='cells', id=qid, ans=ans)); NACT[0] += 1
    return f'<div class="act cells {cls}" id="{qid}" data-vars="x" data-w="{_html.escape(TX(w), quote=True)}">{inner}</div>'


# ---------------------------------------------------------------- hands-on: a table of values, its points, then the line
def TABLINE(qid, m, n, xs_, xr, yr, head, calc, w, task, W=480, H=None, ys=1, yt=None, xt=None, col=_CORAL, after='', L=None):
    """The student fills y for every x. Each right value puts its point on the plane; when all are in, the line is drawn
    through them. calc(x): the substitution shown beside the box (plain math), checked here."""
    rows = []
    for x in xs_:
        y = m * x + n
        chain(f'{calc(x)} = {_nm(y)}'); NCHK[0] += 1
        rows.append([f'${_nm(x)}$', f'${calc(x)}$', ('?', _nm(y), f'מציבים ${_nm(x)}$ במקום $x$: ${calc(x)}$.')])
    if MODE == 'pdf':
        return ('<div class="row eq2"><div>' + GX(xr, yr, [PT(x, m * x + n, _NAVY) for x in xs_] + [LN(m, n, col)], W=W, H=H, ys=ys, yt=yt, xt=xt, L=L)
                + '</div><div>' + TABLE(head, [[r[0], r[1], f'${r[2][1]}$'] for r in rows]) + (BAND('dg', w) if w else '') + '</div></div>')
    inner, ans = CELLT(qid, head, rows, w=w, idle=TX('הקלידו את $y$ בכל שורה, ולחצו Enter. כל ערך נכון מוסיף נקודה לגרף.'), wrap=False, show=True)
    MAN.append(dict(kind='cells', id=qid, ans=ans, gtab=len(xs_))); NACT[0] += 1
    plane = GX(xr, yr, [], W=W, H=H, ys=ys, yt=yt, xt=xt, live=True, extra='__TP__', L=L)
    sc = _json.loads(_html.unescape(re.search(r'data-s="([^"]*)"', plane).group(1)))
    X = lambda v: sc['L'] + (v - sc['x0']) * sc['sx']; Y = lambda v: sc['T'] + (sc['y1'] - v) * sc['sy']
    xa, xb = xr
    if m:
        c0, c1 = sorted(((yr[0] - n) / m, (yr[1] - n) / m)); xa, xb = max(xa, c0), min(xb, c1)
    tp = (f'<g class="tl" style="color:{col}"><line x1="{X(xa):.1f}" y1="{Y(m * xa + n):.1f}" x2="{X(xb):.1f}" y2="{Y(m * xb + n):.1f}" stroke="{col}" stroke-width="3.8" stroke-linecap="round" pathLength="1"/></g>')
    for i, x in enumerate(xs_):
        y = m * x + n
        lab = f'({_num(x)}, {_num(y)})'
        tp += (f'<g class="tp" data-i="{i}"><circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="7.5" fill="{_NAVY}" stroke="#fff" stroke-width="2.4"/>'
               f'<text class="hal" x="{X(x) + 12:.1f}" y="{Y(y) + (21 if m > 0 else -11):.1f}" font-size="16.5" text-anchor="start" fill="{_NAVY}" font-weight="800">{lab}</text></g>')
    plane = plane.replace('__TP__', tp)
    return (f'<div class="act cells gtab gxrow" id="{qid}" data-vars="x" data-w="{_html.escape(TX(w), quote=True)}"><div class="gx-col">{plane}</div>'
            f'<div class="col gx-side"><div class="tasktxt"><b>המשימה:</b> {TX(task)}</div>{inner}{after}</div></div>')


# ---------------------------------------------------------------- hands-on: click the plane where the point is
def PLOTQ(qid, xr, yr, tasks, w, task='לחצו על הגרף, במקום של כל נקודה. קודם $x$: ימינה או שמאלה. אחר כך $y$: למעלה או למטה.', W=470):
    """tasks: (x, y, name). One point at a time; a wrong click shows the point that was marked and says what went wrong."""
    cols = [_CORAL, _TEAL, _PURP, _GOLD, _GRN, _ORG]
    if MODE == 'pdf':
        return ('<div class="row eq2"><div>' + GX(xr, yr, [PT(x, y, cols[i % 6], f'{nm} ({_num(x)}, {_num(y)})') for i, (x, y, nm) in enumerate(tasks)], W=W, eq=True)
                + '</div><div>' + TABLE(['הנקודה', 'הדרך אליה, מראשית הצירים'], [[f'${nm} = ({_nm(x)}, {_nm(y)})$', _way(x, y)] for x, y, nm in tasks]) + '</div></div>')
    for x, y, _ in tasks: assert xr[0] <= x <= xr[1] and yr[0] <= y <= yr[1] and x == int(x) and y == int(y)
    MAN.append(dict(kind='gplot', id=qid, tasks=[[x, y] for x, y, _ in tasks])); NACT[0] += 1
    cfg = dict(tasks=[dict(x=x, y=y, nm=nm, col=cols[i % 6]) for i, (x, y, nm) in enumerate(tasks)], w=TX(w))
    lis = ''.join(f'<li class="gp-t" data-i="{i}"><b style="background:{cols[i % 6]}">{nm}</b>{TX(f"$({_nm(x)}, {_nm(y)})$")}<span class="gp-s"></span></li>' for i, (x, y, nm) in enumerate(tasks))
    return (f'<div class="act gplot gxrow" id="{qid}" data-cfg="{_html.escape(_json.dumps(cfg, ensure_ascii=False), quote=True)}"><div class="gx-col">{GX(xr, yr, [], W=W, eq=True, live=True)}</div>'
            f'<div class="col gx-side"><div class="tasktxt"><b>המשימה:</b> {TX(task)}</div><ol class="gp-list">{lis}</ol>'
            f'<div class="fbbar gfb">לחצו על הגרף, במקום של הנקודה המסומנת.</div><div class="actbar gbar"><button class="abtn ghost shw">הראו לי את הנקודה</button>{RST}<span class="score">0 / {len(tasks)}</span></div></div></div>')


# ---------------------------------------------------------------- hands-on: draw the line by clicking two of its points
def DRAWQ(qid, m, n, xr, yr, w, task, show=(0, 1), W=470, before='', lead=''):
    """The student clicks two points of y = mx + n; the line is drawn through them. A point that is not on the line gets its
    own check: the substitution, and what y should have been. before: what comes first in the side column (a small table of
    values, with its own feedback). task: the instruction of the graph itself, right above its own feedback."""
    if MODE == 'pdf':
        return ('<div class="row eq2"><div>' + GX(xr, yr, [PT(x, m * x + n, _NAVY) for x in show] + [LN(m, n, _CORAL)], W=W, eq=True)
                + '</div><div>' + before + BAND('dg', w) + '</div></div>')
    good = [[x, m * x + n] for x in show]
    for x, y in good: assert xr[0] <= x <= xr[1] and yr[0] <= y <= yr[1] and y == int(y), (x, y)
    bad = next([x, y] for x in range(int(xr[0]), int(xr[1]) + 1) for y in range(int(yr[0]), int(yr[1]) + 1) if abs(y - (m * x + n)) > .5)
    MAN.append(dict(kind='gdraw', id=qid, m=m, n=n, good=good, bad=bad)); NACT[0] += 1
    cfg = dict(m=m, n=n, show=good, w=TX(w))
    return (f'<div class="act gdraw gxrow" id="{qid}" data-cfg="{_html.escape(_json.dumps(cfg, ensure_ascii=False), quote=True)}"><div class="gx-col">{GX(xr, yr, [], W=W, eq=True, live=True)}</div>'
            f'<div class="col gx-side">{before}<div class="tasktxt"><b>{lead or "המשימה:"}</b> {TX(task)}</div>'
            f'<div class="fbbar gfb">לחצו על הגרף, על נקודה אחת של הישר. אחר כך על עוד אחת.</div><div class="actbar gbar"><button class="abtn ghost shw">הראו לי את הישר</button>{RST}</div></div></div>')


# ---------------------------------------------------------------- hands-on: the line lab
def LAB(qid, xr, yr, missions, m=1, n=0, mr=(-3, 3), nr=(-4, 5), mstep=.5, nstep=1, W=470):
    """Two pairs of buttons change m and n; the line, its stair and its crossing of the y axis follow at once, and so does
    the equation. missions: dict(t=task, w=what was seen, m=, n= targets (either may be left out), tg=True to show the
    target as a dashed line, s=(m, n) to start from)."""
    if MODE == 'pdf':
        return ('<div class="row eq2"><div>' + GX(xr, yr, [LN(1, 1, _GREY, note='נקודת ההתחלה'), LN(1, 3, _TEAL, note='$n$ גדל: הישר עלה'), LN(2, 1, _CORAL, note='$m$ גדל: תלול יותר'), LN(-1, 1, _PURP, note='$m$ שלילי: יורד')], W=W, eq=True)
                + '</div><div>' + TABLE(['מה משנים', 'מה רואים'], [[x['t'], x['w']] for x in missions]) + '</div></div>')
    for x in missions:
        if x.get('tg'): assert 'm' in x and 'n' in x
        for key, (lo, hi), stp in (('m', mr, mstep), ('n', nr, nstep)):
            if key in x: assert lo <= x[key] <= hi and abs(x[key] / stp - round(x[key] / stp)) < 1e-9, x
    MAN.append(dict(kind='glab', id=qid, m=m, n=n, mstep=mstep, nstep=nstep, missions=[{k_: x[k_] for k_ in ('m', 'n', 's') if k_ in x} for x in missions])); NACT[0] += 1
    cfg = dict(m=m, n=n, mr=list(mr), nr=list(nr), ms=mstep, ns=nstep, missions=[dict(x, t=TX(x['t']), w=TX(x['w'])) for x in missions])
    ctl = lambda key, name, cl: (f'<div class="lab-ctl {cl}"><span class="lab-nm">{TX(name)}</span><button type="button" class="lb" dir="ltr" data-k="{key}" data-d="-1" aria-label="להקטין">−</button>'
                                 f'<output class="lab-v{key}" dir="ltr"></output><button type="button" class="lb" dir="ltr" data-k="{key}" data-d="1" aria-label="להגדיל">+</button></div>')
    return (f'<div class="act glab gxrow" id="{qid}" data-cfg="{_html.escape(_json.dumps(cfg, ensure_ascii=False), quote=True)}"><div class="gx-col">{GX(xr, yr, [], W=W, eq=True, live=True)}</div>'
            f'<div class="col gx-side"><div class="lab-top"><div class="lab-eqs"><div class="lab-eq eq" dir="ltr"></div><div class="lab-wr"></div></div>'
            f'<div class="lab-ctls">{ctl("m", "$m$, השיפוע", "cm")}{ctl("n", "$n$, החותך", "cn")}</div></div>'
            f'<div class="lab-say"><p class="lab-sm"></p><p class="lab-sn"></p></div>'
            f'<div class="tasktxt lab-mis"><b class="lab-mk"></b> <span class="lab-mt"></span></div>'
            f'<div class="fbbar gfb">שנו את המספרים בכפתורים, והסתכלו על הישר.</div><div class="actbar gbar"><button class="abtn nxm">המשימה הבאה</button>{RST}</div></div></div>')


# ---------------------------------------------------------------- one line per plane: which equation is it?
def GMATCH(aid, task, cards, cols=4, hint='בדקו שוב את שני הדברים: הישר עולה או יורד? ואיפה הוא חותך את ציר $y$?'):
    """cards: (plane html, [options], index of the right one, why). The sorter engine: one right option per card."""
    if MODE == 'pdf':
        return '<div class="row eq2 g4">' + ''.join(f'<div>{pl}<p><b>{TX(opts[a])}</b>. {TX(why)}</p></div>' for pl, opts, a, why in cards) + '</div>'
    MAN.append(dict(kind='sorter', id=aid, rows=[_html.unescape(re.sub('<[^>]+>', '', TX(opts[a]))) for _, opts, a, _ in cards])); NACT[0] += 1
    cs = ''
    for i, (pl, opts, a, why) in enumerate(cards):
        bs = ''.join(f'<button class="so" data-i="{j}">{TX(o)}</button>' for j, o in enumerate(opts))
        cs += f'<div class="srow gm-card" data-a="{a}" data-h="{_html.escape(TX(hint), quote=True)}" data-w="{_html.escape(TX(why), quote=True)}"><b class="gm-n">{i + 1}</b>{pl}<div class="gm-o">{bs}</div></div>'
    return (f'<div class="act sorter gmatch" id="{aid}"><div class="gm-grid" style="grid-template-columns:repeat({cols},minmax(0,1fr))">{cs}</div>'
            f'<div class="gm-foot"><div class="fbbar">{TX(task)}</div><div class="actbar">{RST}<span class="score">0 / {len(cards)}</span></div></div></div>')


# ---------------------------------------------------------------- a plane beside a column; a worked example beside a plane
def GSIDE(plane, col, gw=None):
    if MODE == 'pdf': return f'<div class="row eq2"><div>{plane}</div><div>{col}</div></div>'
    w = gw or int(re.search(r'max-width:(\d+)px', plane).group(1)) + 22
    return f'<div class="gside" style="--gw:{w}px"><div class="gx-col">{plane}</div><div class="col">{col}</div></div>'


def WROWS(rows, size='sm', fin=True):
    """Numbered lines, one per click: (click, note, math or ''). The math is already checked (TAIL, CHK, LCHK: '~')."""
    out = ''
    for i, row in enumerate(rows):
        n, note, m = row[:3]
        if m and not m.startswith('~'): chain(m); NCHK[0] += 1
        inner = f'<div class="wn"><b>{i + 1}</b><span>{TX(note)}</span></div>{EQ(m.lstrip("~")) if m.strip("~") else ""}{row[3] if len(row) > 3 else ""}'
        cl = 'wkr' + (' fin' if fin and i == len(rows) - 1 else '')
        out += ST(n, inner, cls=cl) if n else f'<div class="{cl}">{inner}</div>'
    return f'<div class="wk {size}">{out}</div>'


def GWORK(sid, tag, title, stem, steps, plane, tip=None, size='sm', gw=None, after=''):
    """A worked example beside a large plane: the full question on top of the steps, one line per click; the plane's own
    clicks are set in its items, so a point appears with the line that finds it. steps: (math, note)."""
    stem_html = ''.join(f'<p>{TX(x)}</p>' for x in stem)
    if MODE == 'pdf':
        li = ''.join(f'<li>{TX(x[1])} {_MI(x[0].lstrip("~")) if x[0].strip("~") else ""}{x[2] if len(x) > 2 else ""}</li>' for x in steps)
        for x in steps:
            if x[0] and not x[0].startswith('~'): chain(x[0]); NCHK[0] += 1
        S(sid, title, title, f'<div class="qstem">{stem_html}</div><div class="row eq2"><div>{plane}</div><div><ol class="steps">{li}</ol>' + (BAND('tip', tip) if tip else '') + after + '</div></div>')
        return
    col = f'<div class="card qstem">{stem_html}</div>' + WROWS([(i + 1, x[1], x[0]) + tuple(x[2:3]) for i, x in enumerate(steps)], size) + (BAND('tip', tip, len(steps) + 1) if tip else '') + after
    S(sid, title, title, GSIDE(plane, col, gw), kick=KICK(tag), cls='qslide')


# ---------------------------------------------------------------- the line on Shay's board
def LCHK(line_, m, n, xs=(0, 1)):
    """A worked line of a line's equation (y - 2 = 4x - 12): it must hold at every point of the final line y = mx + n."""
    for x in xs:
        eq_check(line_, {'x': float(x), 'y': m * x + n}); NCHK[0] += 1
    return '~' + line_


def LMAP(m, n, notes=('התבנית, במילים', 'ומתחת: המספרים'), n0=0, ns=None):
    """y = m·x + n: the template in words (שיפוע, חותך), the numbers under it."""
    c, rows = line_rows(m, n)
    return TMAP(c, rows, list(notes), None, 1, n0, None, ns=ns)


def PSMAP(x1, y1, m, mf, nf, notes=('הנוסחה, נקודה ושיפוע', 'מציבים את המספרים מהשאלה'), n0=0, ns=None, k='g'):
    """y - y₁ = m·(x - x₁), a label under every letter, the numbers of the question under them. The numbers row is checked at
    the point and on the final line y = mf·x + nf."""
    c, rows, lab = ps_rows(x1, y1, m, k)
    line_ = ' '.join(rows[1])
    for x, y in ((x1, y1), (x1 + 1, mf * (x1 + 1) + nf), (x1 + 3, mf * (x1 + 3) + nf)):
        eq_check(line_, {'x': float(x), 'y': float(y)}); NCHK[0] += 1
    return TMAP(c, rows, list(notes), lab, 0, n0, None, ns=ns)


def SMAP(p1, p2, frac, res, notes=('הנוסחה של השיפוע', 'מציבים: נקודה 2 בכתום, נקודה 1 בירוק'), n0=0, ns=None):
    """m = (y₂ - y₁)/(x₂ - x₁), then the numbers of the two points, the differences and the slope; checked as a chain."""
    c, rows, ar = slope_rows(p1, p2, frac, res)
    chain(' '.join(x for x in rows[1][2:] if x)); NCHK[0] += 1
    return TMAP(c, rows, list(notes), None, 1, n0, None, ar, ns)


def LBOARD(sid, tag, title, stem, blocks, tip=None, kick=None, side=''):
    """A worked example on Shay's board: the full question on top; then the blocks in order, one row or line per click:
    ('map', builder(n0), number of rows) or ('lines', [(math, note), ...]). Lines are pre-checked (CHK, LCHK, TAIL: '~'),
    or checked here as a numeric chain. side: html in a column beside the board (a plane)."""
    stem_html = ''.join(f'<p>{TX(x)}</p>' for x in stem)
    for blk in blocks:
        if blk[0] == 'lines':
            for m, _ in blk[1]:
                if m and not m.startswith('~'): chain(m); NCHK[0] += 1
    if MODE == 'pdf':
        h = f'<div class="qstem">{stem_html}</div>'
        b = 1
        for blk in blocks:
            if blk[0] == 'map': h += blk[1](0)
            else:
                h += f'<ol class="steps" start="{b}">' + ''.join(f'<li>{TX(note)} {_MI(m.lstrip("~")) if m.strip("~") else ""}</li>' for m, note in blk[1]) + '</ol>'
                b += len(blk[1])
        S(sid, title, title, h + (BAND('tip', tip) if tip else '') + side)
        return
    k, b, h = 1, 1, ''
    last = max(i for i, x in enumerate(blocks) if x[0] == 'lines') if any(x[0] == 'lines' for x in blocks) else -1
    for j, blk in enumerate(blocks):
        if blk[0] == 'map':
            h += f'<div class="bdm">{blk[1](k)}</div>'; k += blk[2]
            continue
        rows = blk[1]; n = len(rows)
        cols = 1 if n == 1 else 2 if (n <= 4 or side) else 3
        items = ''.join(ST(k + i, f'<div class="wn"><b>{b + i}</b><span>{TX(note)}</span></div>{_EQ(m.lstrip("~")) if m.strip("~") else ""}',
                           cls='wkr' + (' fin' if j == last and i == n - 1 else '')) for i, (m, note) in enumerate(rows))
        st = f' style="grid-template-rows:repeat({-(-n // cols)},auto)"' if cols > 1 else ''
        h += f'<div class="wk bdl{f" c{cols}" if cols > 1 else ""}"{st}>{items}</div>'
        k += n; b += n
    if tip: h += BAND('tip', tip, k)
    body = f'<div class="bd"><div class="card qstem bdq">{stem_html}</div>{h}</div>'
    if side: body = f'<div class="row g55 fw"><div>{body}</div><div class="col">{side}</div></div>'
    S(sid, title, title, body, kick=kick or KICK(tag), cls='qslide')


def SORTERP(aid, title, h, task, options, rows, side):
    """A sorter beside a picture (a plane): every row gets one of the options."""
    if MODE == 'pdf':
        t = ''.join(f'<tr><td>{TX(a)}</td><td><b>{TX(options[b])}</b></td><td>{TX(c)}</td></tr>' for a, b, c in rows)
        S(aid, title, h, f'<div class="row eq2"><div>{side}</div><div><p>{TX(task)}</p><table class="tbl2"><tr><th>השורה</th><th>תשובה</th><th>נימוק</th></tr>{t}</table></div></div>')
        return
    MAN.append(dict(kind='sorter', id=aid + '-w', rows=[_html.unescape(re.sub('<[^>]+>', '', TX(options[b]))) for _, b, _ in rows]))
    NACT[0] += 1
    r = ''
    for a, b, c in rows:
        bs = ''.join(f'<button class="so" data-i="{i}">{TX(o)}</button>' for i, o in enumerate(options))
        r += f'<tr class="srow" data-a="{b}" data-w="{_html.escape(TX(c), quote=True)}"><td>{TX(a)}</td><td>{bs}</td></tr>'
    act = (f'<div class="act sorter" id="{aid}-w"><div class="tasktxt"><b>המשימה:</b> {TX(task)}</div><table class="stbl">{r}</table>'
           f'<div class="fbbar">בחרו תשובה בכל שורה.</div><div class="actbar">{RST}<span class="score">0 / {len(rows)}</span></div></div>')
    S(aid, title, h, f'<div class="row g55"><div class="col">{side}</div><div>{act}</div></div>', kick=KICK('פעילות'))


G.update({
 'chotech': dict(h='חותך', en='y-intercept', p='המספר $n$ במשוואת הישר: שם הישר חותך את ציר $y$.', f='בישר $y = mx + n$ הישר חותך את ציר $y$ בנקודה $(0, n)$.', ex='$y = 2x - 3$ חותך את ציר $y$ ב-$(0, -3)$.', tr='$n$ נקרא עם הסימן שלו.'),
 'point': dict(h='נקודה במערכת צירים', en='Point', p='זוג מספרים $(x, y)$: קודם $x$, ואחר כך $y$.', f='הנקודה $(x, y)$ נמצאת $x$ צעדים ימינה (או שמאלה, אם $x$ שלילי) ו-$y$ צעדים למעלה (או למטה).', ex='$(3, 1)$: 3 ימינה, 1 למעלה.', tr='על ציר $x$: $y = 0$. על ציר $y$: $x = 0$.'),
})
