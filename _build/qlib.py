# Shared helpers for the deck, the summary PDF and the booklet: plain-syntax math, prose markup, a numeric checker.
# Math is written once in a plain syntax (8x^2-6x-5, x^(a+b), {1|6x} for a colour) and is used three ways:
# rendered as HTML (PM), checked numerically in Python (same/ev), and checked in the browser (act.js, same grammar).
import re, html as _h

HEB = re.compile(r'[֐-׿]')


# ---------------------------------------------------------------- rendering
def _grp(s, i, o='(', c=')'):
    """s[i] == o. Return (inner, index after the matching close)."""
    d = 0
    for j in range(i, len(s)):
        if s[j] == o: d += 1
        elif s[j] == c:
            d -= 1
            if d == 0: return s[i + 1:j], j + 1
    raise ValueError('unbalanced: ' + s)


def _top_split(body, sep='|'):
    """Split at the first separator that is not inside braces or brackets."""
    d = 0
    for j, ch in enumerate(body):
        if ch in '{(': d += 1
        elif ch in '})': d -= 1
        elif ch == sep and d == 0: return body[:j], body[j + 1:]
    raise ValueError('no top level separator: ' + body)


def _unroot(s):
    """{r|a} -> ((a)^0.5), so the checker reads a square root as a power."""
    out, i = '', 0
    while i < len(s):
        if s.startswith('{r|', i):
            a, i = _grp(s, i, '{', '}')
            out += f'(({_unroot(a[2:])})^0.5)'
        else:
            out += s[i]; i += 1
    return out


# the radical sign: it stretches to the height of what is under it, and its tip meets the bar (.rb)
RAD = '<svg class="rs" viewBox="0 0 12 24" preserveAspectRatio="none" aria-hidden="true"><path d="M.6 14.5 3.6 12.6 7 23 12 .6" fill="none" stroke="currentColor" stroke-width="1.8" vector-effect="non-scaling-stroke" stroke-linejoin="round"/></svg>'


def _unfrac(s):
    """{f|a|b} -> ((a)/(b)), recursively, so the checker reads a fraction as a division."""
    out, i = '', 0
    while i < len(s):
        if s.startswith('{f|', i):
            a, i = _grp(s, i, '{', '}')
            n, d = _top_split(a[2:])
            out += f'(({_unfrac(n)})/({_unfrac(d)}))'
        else:
            out += s[i]; i += 1
    return out


def PM(s):
    """Plain math to HTML. ^2, ^(a+b) -> superscript; * -> middle dot; - -> minus; letters italic;
    {1|...} colour 1 to 4, {x|...} struck out, {b|...} boxed; "..." Hebrew words; _ a thin gap."""
    out, i, prev = [], 0, False   # prev: the last thing written was an operand, so a following + or - is binary
    s = s.strip()
    while i < len(s):
        c = s[i]
        if c == ' ':
            i += 1
        elif c == '@':
            out.append(f'<span class="optag">/ {PM(s[i + 1:])}</span>'); break
        elif c == '^':
            if s[i + 1] == '(':
                a, i = _grp(s, i + 1)
            else:
                m = re.match(r'-?(?:\d+|[a-zA-Z])', s[i + 1:]); a = m.group(0); i += 1 + len(a)
            out.append(f'<sup>{PM(a)}</sup>'); prev = True
        elif c == '{' and s[i + 1:i + 3] == 'f|':
            a, i = _grp(s, i, '{', '}')
            num, den = _top_split(a[2:])
            out.append(f'<span class="frac"><span>{PM(num)}</span><span>{PM(den)}</span></span>'); prev = True
        elif c == '{' and s[i + 1:i + 3] == 'r|':
            a, i = _grp(s, i, '{', '}')
            out.append(f'<span class="rt">{RAD}<span class="rb">{PM(a[2:])}</span></span>'); prev = True
        elif s.startswith('₁,₂', i):      # the two solutions together, one subscript (meeting 5 on)
            out.append('<sub class="s12">1,2</sub>'); i += 3; prev = True
        elif c == ',' and s[i + 1:i + 2] in tuple('₀₁₂₃'):
            out.append(','); i += 1
        elif c == '{':
            a, i = _grp(s, i, '{', '}')
            k, body = a.split('|', 1)
            inner = PM(body)
            # a coloured piece that starts with a sign after an operand: the sign is binary, so it gets its spaces
            if prev and body.lstrip()[:1] in '+-':
                inner = ' ' + inner[0] + ' ' + inner[1:]
            out.append(f'<span class="k{k}">{inner}</span>'); prev = True
        elif c == '"':
            j = s.index('"', i + 1)
            out.append(f'<span class="mh" dir="rtl">{s[i + 1:j]}</span>'); i = j + 1; prev = True
        elif c in '+-':
            sym = '+' if c == '+' else '−'
            out.append(f' {sym} ' if prev else sym); prev = False; i += 1
        elif c in '=≠≈':
            out.append(f' {c} '); prev = False; i += 1
        elif c in '<>≤≥':
            if s[i + 1:i + 2] == '=': c = {'<': '≤', '>': '≥'}[c]; i += 1
            out.append(f' {_h.escape(c)} '); prev = False; i += 1
        elif c in '*·':
            out.append('·'); prev = False; i += 1
        elif c in '/÷':
            out.append(' ÷ ' if c == '÷' else '/'); prev = False; i += 1
        elif c == '_':
            out.append(' '); i += 1
        elif c.isalpha() and not HEB.match(c):
            out.append(f'<i>{c}</i>'); prev = True; i += 1
        elif c == '(':
            out.append('('); prev = False; i += 1
        elif c == ',':
            out.append(', '); prev = False; i += 1
        else:
            out.append(_h.escape(c)); prev = c.isdigit() or c in ')]?'; i += 1
    return ''.join(out)


def MI(s):
    return f'<span class="m" dir="ltr">{PM(s)}</span>'


def EQ(s, cls=''):
    return f'<div class="eq {cls}" dir="ltr">{PM(s)}</div>'


# a number, with its minus sign when it has one, so the minus stays on the left inside the LTR run
NUM = re.compile(r'(?:(?<![^\s(>])[−-]|(?<![\w.,/]))(?:\d{1,3}(?:,\d{3})+(?:\.\d+)?%?|\d+(?:\.\d+)*%?)')


def TX(s):
    """Prose markup: $math$, [[key|text]] for a glossary term, **bold**, and LTR isolation of every number."""
    s = re.sub(r'\[\[(\w+)\|([^\]]+)\]\]', r'<span class="term" data-t="\1">\2</span>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s, flags=re.S)
    out = []
    for p in re.split(r'(\$[^$]+\$)', s):
        if p.startswith('$') and p.endswith('$') and len(p) > 1:
            out.append(MI(p[1:-1]))
        else:
            out.append(''.join(seg if seg.startswith('<') else NUM.sub(lambda m: f'<span class="n">{m.group(0)}</span>', seg) for seg in re.split(r'(<[^>]+>)', p)))
    return ''.join(out)


# ---------------------------------------------------------------- numeric checker (the same grammar as act.js)
def strip(s):
    """Plain syntax without the display markup."""
    s = re.sub(r'@[^;]*', '', s)
    if '{r|' in s: s = _unroot(s)
    s = _unfrac(s)
    s = re.sub(r'\{\w\|', '', s).replace('}', '').replace('_', '').replace('·', '*').replace('÷', '/').replace('−', '-')
    s = s.replace('<=', '≤').replace('>=', '≥')
    return re.sub(r'"[^"]*"', '', s).replace(' ', '')


class _P:
    def __init__(self, s, env): self.s, self.i, self.env = s, 0, env
    def pk(self): return self.s[self.i] if self.i < len(self.s) else ''
    def expr(self):
        v = self.term()
        while self.pk() in ('+', '-'):
            c = self.pk(); self.i += 1; t = self.term(); v = v + t if c == '+' else v - t
        return v
    def term(self):
        v = self.unary()
        while True:
            c = self.pk()
            if c == '*': self.i += 1; v *= self.unary()
            elif c == '/': self.i += 1; v /= self.unary()
            elif c and (c.isalnum() or c == '('): v *= self.power()
            else: return v
    def unary(self):
        if self.pk() == '-': self.i += 1; return -self.unary()
        if self.pk() == '+': self.i += 1; return self.unary()
        return self.power()
    def power(self):
        b = self.atom()
        if self.pk() == '^': self.i += 1; return b ** self.unary()
        return b
    def atom(self):
        c = self.pk()
        if c == '(':
            self.i += 1; v = self.expr(); assert self.pk() == ')', 'missing ) in ' + self.s; self.i += 1; return v
        m = re.match(r'\d+(?:\.\d+)?', self.s[self.i:])
        if m: self.i += len(m.group(0)); return float(m.group(0))
        if c.isalpha(): self.i += 1; return self.env[c]
        raise ValueError(f'cannot read {self.s!r} at {self.i}')


def ev(s, k=0, at=None):
    s = strip(s)
    env = {ch: (2.718281828459045 if ch == 'e' else 0.6 + ((ord(ch) * 7 + k * 13) % 19) / 9) for ch in 'abcdefghijklmnopqrstuvwxyz'}
    env.update(at or {})
    p = _P(s, env); v = p.expr()
    assert p.i == len(s), f'trailing text in {s!r} at {p.i}'
    return v


def same(a, b):
    return all(abs(ev(a, k) - ev(b, k)) <= 1e-7 * max(1, abs(ev(a, k))) for k in range(4))


def chain(line, ans=None):
    """Every side of A = B = C is the same expression (and equals ans when given)."""
    sides = [x for x in strip(line).split('=') if x]
    for x in sides[1:]:
        assert same(sides[0], x), f'not equal: {sides[0]}  vs  {x}   in {line}'
    if ans is not None:
        assert same(sides[-1], ans), f'does not reach the answer {ans}: {line}'


# ---------------------------------------------------------------- equations and inequalities
REL = re.compile(r'(≤|≥|<|>|=)')
FLIP = {'<': '>', '>': '<', '≤': '≥', '≥': '≤'}


def rel_split(line):
    p = REL.split(strip(line))
    return p[0::2], p[1::2]


def _close(a, b):
    return abs(a - b) <= 1e-9 * max(1, abs(a), abs(b))


def _holds(a, op, b):
    return {'=': _close(a, b), '<': a < b - 1e-12, '>': a > b + 1e-12, '≤': a <= b + 1e-12, '≥': a >= b - 1e-12}[op]


def ineq_parts(ans):
    """'x<-3' -> ('x', '<', -3.0)."""
    sides, ops = rel_split(ans)
    assert len(ops) == 1 and ops[0] != '=' and re.fullmatch(r'[a-z]', sides[0]), ans
    return sides[0], ops[0], ev(sides[1])


def eq_check(line, sol):
    """Every side of an equation line has the same value at the solution (a dict of the unknowns)."""
    sides, ops = rel_split(line)
    assert ops and all(o == '=' for o in ops), 'not an equation: ' + line
    vals = [ev(x, at=sol) for x in sides]
    assert all(_close(vals[0], v) for v in vals[1:]), f'the solution {sol} does not satisfy: {line}  {vals}'


def ineq_check(line, var, op, bound):
    """A step of an inequality keeps the same solution set: equality on the boundary, true inside, false outside."""
    sides, ops = rel_split(line)
    if all(o == '=' for o in ops):
        return eq_check(line, {var: bound})
    assert len(ops) == 1, 'one relation per line: ' + line
    o = ops[0]
    L, R = sides
    assert _close(ev(L, at={var: bound}), ev(R, at={var: bound})), f'boundary {bound} lost in: {line}'
    inside = bound - 1 if op in '<≤' else bound + 1
    outside = bound + 1 if op in '<≤' else bound - 1
    assert _holds(ev(L, at={var: inside}), o, ev(R, at={var: inside})), f'{var}={inside} should satisfy: {line}'
    assert not _holds(ev(L, at={var: outside}), o, ev(R, at={var: outside})), f'{var}={outside} should not satisfy: {line}'
    assert (o in '≤≥') == (op in '≤≥'), f'strict and non strict mixed: {line}'


def step_check(line, target=None, sol=None):
    """One worked line. sol: a dict (equation or system) or (var, op, bound) for an inequality."""
    if isinstance(sol, tuple): return ineq_check(line, *sol)
    if isinstance(sol, dict) and REL.search(strip(line)) and not (('=' in strip(line)) and target is not None and line.startswith('=')):
        return eq_check(line, sol)
    if line.startswith('='): return chain(line[1:], target)
    return chain(line)


def solution_of(expr, a):
    """From a question (an equation, an inequality, or two equations 'e1;e2') and its answer: the solution every
    worked line must keep. The question itself is checked against the answer. None when the question is an expression."""
    if not expr or not REL.search(strip(expr)): return None
    if isinstance(a, dict): sol = {k: ev(v) for k, v in a.items()}
    elif REL.search(strip(a)): sol = ineq_parts(a)
    else:
        vs = sorted(set(re.findall(r'[a-z]', strip(expr))) - {'e'})
        assert len(vs) == 1, ('one unknown expected', expr)
        sol = {vs[0]: ev(a)}
    for part in strip(expr).split(';'):
        step_check(part, None, sol)
    return sol


# ---------------------------------------------------------------- the board map (meeting 3 on)


def TMAP(cols, rows, notes=(), labels=None, lab_after=1, n0=0, hl=None, arrows=None, ns=None):
    """Shay's board, as a grid: the template in words on top, and under it, arrow by arrow, the numbers of the question,
    then the same line with every factor as a decimal. Every column keeps its colour from row to row, so each number can be
    traced back to its place in the template (and, with HL, to the question).
    cols: a colour key per column, g b p o t ('' = an operator column). rows: lists of plain-math cells ('' = empty).
    notes: one short Hebrew note per row, at the right. labels: a Hebrew label per column, under row lab_after.
    n0: the click of row 0 (row k at n0 + k); 0 shows everything (summary PDF, booklet, staged solutions).
    hl: {row: (c0, c1)} a green band over the columns c0..c1 of that row (the factors that are multiplied together).
    ns: the click of every row, instead of n0 (0 = shown from the start). Row 0 is the template: its cells are chips."""
    nc, hl = len(cols), hl or {}
    for r in rows: assert len(r) == nc, ('a row of the board map has the wrong length', r)
    out, gr = [], 1

    def cell(k, cls, html, r, c, rtl=False):
        k = ns[k] if ns else (n0 + k if n0 else 0)
        st = f' st" data-n="{k * 10}' if k else ''
        d = ' dir="rtl"' if rtl else ''
        out.append(f'<div class="{cls}{st}"{d} style="grid-row:{r};grid-column:{c}">{html}</div>')
    for r, row in enumerate(rows):
        if r:
            for c in range(nc):
                a = arrows[r][c] if arrows else (cols[c] and row[c] and rows[r - 1][c] and row[c] != rows[r - 1][c])
                if a: cell(r, f'ta k-{cols[c] or "n"}', '↓', gr, c + 1)
            gr += 1
        b0, b1 = hl.get(r, (-1, -1))
        for c, x in enumerate(row):
            if x == '': continue
            band = (' hlb' + (' hlL' if c == b0 else '') + (' hlR' if c == b1 else '')) if b0 <= c <= b1 else ''
            cls = (f'tc k-{cols[c]}' if cols[c] else 'tc tmo') + (' tw' if r == 0 and cols[c] else '') + band
            cell(r, cls, PM(x), gr, c + 1)
        if notes and r < len(notes) and notes[r]: cell(r, 'tnote', TX(notes[r]), gr, nc + 1, True)
        gr += 1
        if labels and r == lab_after:
            for c, lab in enumerate(labels):
                if lab: cell(r, f'tml k-{cols[c] or "n"}', TX(lab), gr, c + 1, True)
            gr += 1
    return f'<div class="tmap" dir="ltr" style="grid-template-columns:repeat({nc},auto) auto">{"".join(out)}</div>'


def HL(k, text):
    """A number in the question, coloured like its place in the board map."""
    return f'<span class="hl hl-{k}">{text}</span>'


def _dec(v):
    v = round(v, 6)
    return str(int(v)) if v == int(v) else repr(v)


def _nm2(v):
    return str(int(v)) if v == int(v) else repr(v)


def pct_rows(base, changes, final, lab=('המחיר המקורי', 'המחיר החדש'), words=('מחיר מקורי', 'מחיר חדש')):
    """The percentages template of the board, as TMAP arguments: מחיר מקורי · (1 ± p/100) [· (1 ± p₂/100)] = מחיר חדש, the
    numbers of the question under it, and every factor as a decimal under them. changes: [('+', 30), ('-', 20)].
    Returns cols, rows, labels (under the numbers row) and the green band over the factors of the decimals row."""
    k = len(changes)
    cols, r0, r1, r2, lb = ['g'], [f'"{words[0]}"'], [base], [base], [lab[0]]
    for i, (sg, p) in enumerate(changes):
        sub = '' if k == 1 else '₁₂₃'[i]
        cols += ['', 'bp'[i % 2]]
        r0 += ['·', f'(1 ± {{f|p{sub}|100}})']
        r1 += ['·', f'(1 {sg} {{f|{_nm2(p)}|100}})']
        r2 += ['·', _dec(1 + (p if sg == '+' else -p) / 100)]
        lb += ['', f'{"עלייה" if sg == "+" else "ירידה"} של {_nm2(p)}%']
    cols += ['', 'o']; r0 += ['=', f'"{words[1]}"']; r1 += ['=', final]; r2 += ['=', final]; lb += ['', lab[1]]
    return cols, [r0, r1, r2], lb, {2: (2, 2 * k)}


def fn_rows(words, syms, cols=('o', '', 'g', '', 'b', '', 'p')):
    """A function from a story, as TMAP arguments: the sentence in words, and the symbols (or numbers) under every word."""
    return list(cols), [[f'"{w}"' if w not in '=+-·' else w for w in words], syms]


# ---------------------------------------------------------------- the straight line on the board (meeting 4 on)
def _pv(v):
    """A number as it is substituted: a negative one in brackets."""
    s = str(v)
    return f'({s})' if s.startswith('-') else s


def line_rows(m, n):
    """The line y = m·x + n: the template in words (שיפוע, חותך: Sarig's short name for the y-intercept), and under it the
    numbers of the question. Returns cols, rows for TMAP."""
    return ['', '', 'b', '', '', '', 'g'], [['y', '=', '"שיפוע"', '·', 'x', '+', '"חותך"'], ['y', '=', _pv(m), '·', 'x', '+', _pv(n)]]


def ps_rows(x1, y1, m, k='g'):
    """The line through a point with a given slope, y − y₁ = m·(x − x₁) (Sarig, presentation 3, slide 13): the formula, a
    label in words under each letter, and the numbers of the question under them. k: the colour of the point.
    Returns cols, rows, labels (under row 0) for TMAP."""
    cols = ['', '', k, '', 'b', '', '', k, '']
    r0 = ['y', '-', 'y₁', '=', 'm', '·(x', '-', 'x₁', ')']
    r1 = ['y', '-', _pv(y1), '=', _pv(m), '·(x', '-', _pv(x1), ')']
    lab = ['', '', 'y של הנקודה', '', 'השיפוע', '', '', 'x של הנקודה', '']
    return cols, [r0, r1], lab


def slope_rows(p1, p2, frac, res):
    """The slope from two points, m = (y₂ − y₁)/(x₂ − x₁): the formula, then the numbers (point 2 orange, point 1 green), the
    differences and the result. frac: the differences as '{f|3|2}'; res: '1.5' (None: the fraction is the slope). Returns cols, rows, arrows for TMAP."""
    (xa, ya), (xb, yb) = p1, p2
    cols = ['b', '', '', '', '', '', '']
    r0 = ['m', '=', '{f|{O|y₂} - {G|y₁}|{O|x₂} - {G|x₁}}', '', '', '', '']
    r1 = ['m', '=', f'{{f|{{O|{_pv(yb)}}} - {{G|{_pv(ya)}}}|{{O|{_pv(xb)}}} - {{G|{_pv(xa)}}}}}', '=', frac] + (['=', res] if res else ['', ''])
    return cols, [r0, r1], [None, [0, 0, 1, 0, 0, 0, 0]]


# ---------------------------------------------------------------- the quadratic equation on the board (meeting 5 on)
def abc_rows(a, b, c):
    """ax² + bx + c = 0, and under every letter its number (a purple, b blue, c green). Returns cols, rows for TMAP."""
    return (['p', '', '', 'b', '', '', 'g', ''],
            [['a', '·x^2', '+', 'b', '·x', '+', 'c', '= 0'], [_pv(a), '·x^2', '+', _pv(b), '·x', '+', _pv(c), '= 0']])


def roots_rows(a, b, c):
    """The roots formula, x₁,₂ = (-b ± √(b² - 4ac)) / 2a, and the numbers of the question in the same places."""
    r0 = ['x₁,₂', '=', '{f|-{B|b}_±_{r|{B|b}^2 - 4·{P|a}·{G|c}}|2·{P|a}}']
    r1 = ['x₁,₂', '=', f'{{f|-{{B|{_pv(b)}}}_±_{{r|{{B|{_pv(b)}}}^2 - 4·{{P|{_pv(a)}}}·{{G|{_pv(c)}}}}}|2·{{P|{_pv(a)}}}}}']
    return ['', '', ''], [r0, r1], [None, [0, 0, 1]]


def vertex_rows(a, b, frac, res):
    """The x of the vertex, -b / 2a, and the numbers of the question under it."""
    r0 = ['x', '=', '{f|-{B|b}|2·{P|a}}', '', '', '', '']
    r1 = ['x', '=', f'{{f|-{{B|{_pv(b)}}}|2·{{P|{_pv(a)}}}}}'] + (['=', frac, '=', res] if frac else ['=', res, '', ''])
    return [''] * 7, [r0, r1], [None, [0, 0, 1, 0, 0, 0, 0]]


def root_line(line, *roots):
    """A worked line of a quadratic equation, checked and returned with '~' (so the generic check skips it).
    roots: in the order of the formula (the one with + first). A line with ± must give the first root with + and the
    second with -; a line x₁ = ... or x₂ = ... must be a true chain that ends at its root; any other line is an equation
    (or a number chain) that holds at every root."""
    if line.startswith('~'): return line
    if '±' in line:
        sides = line.split('=')[1:]
        for sg, r in zip('+-', roots if len(roots) > 1 else roots * 2):
            for x in sides: assert _close(ev(x.replace('±', sg)), r), (line, sg, ev(x.replace('±', sg)), r)
    elif line[:2] in ('x₁', 'x₂'):
        t = line.split('=', 1)[1]; chain(t)
        r = roots[0 if line[1] == '₁' else -1]
        assert _close(ev(t.split('=')[-1]), r), (line, r)
    elif re.search('[a-z]', strip(line)):
        for r in roots: eq_check(line, {'x': float(r)})
    else: chain(line)
    return '~' + line
