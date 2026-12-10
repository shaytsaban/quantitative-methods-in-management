# Meeting 4, in deck order. Run through build_deck.py 4 / build_summary.py 4.
# Built 2026-12-10 from Sarig's presentation 3, "הפונקציה הליניארית" (214249), and rebuilt the same day after Shay's review
# ("the graphs are not clear, the activities are not good enough, the build-up is not gradual enough for a weak class"):
# large graphs with every equation on its line (content_l4lib.py: GX and its enlarged view), hands-on work on the graph
# before every rule, and one idea per slide.
# Opening: a short recap of meeting 3. Part 1: the plane and the line y = mx + n. Part 2: the equation of a line, from a
# point and a slope (Sarig's formula y - y1 = m(x - x1)) and from two points. Part 3: parallel and perpendicular lines (the
# part that moves to the next meeting if class does not reach it). Part 4: the rules, what to do at home, home practice.
# Not here: the intersection of two lines (Sarig 3, slide 18) goes with presentation 4 (content_later_inter.py).
# Every solution follows Shay's board: the formula, and under every letter its number from the question (qlib line_rows,
# ps_rows, slope_rows); the numbers of the question coloured like their places (slope blue, point 1 green, point 2 orange).
exec(R('content_l3lib.py'))
exec(R('content_l4lib.py'))

LMETA = dict(date='', h1=('הקו הישר:', 'הפונקציה הלינארית'), title='הקו הישר: הפונקציה הלינארית',
             sub='מסמנים נקודות, הופכים טבלה לקו, משנים את השיפוע ואת החותך ורואים מה קורה לישר, ומוצאים את המשוואה שלו. בכל נושא: קודם מתנסים על הגרף, אחר כך הכלל, ואז תרגול.',
             cover='חזרה על מפגש 3; מערכת צירים ונקודות; מטבלה לקו ישר; הפונקציה הלינארית: שיפוע וחותך; נקודות על הישר, שרטוט, וחיתוך עם הצירים; שיפוע משתי נקודות; משוואת ישר לפי נקודה ושיפוע, ולפי שתי נקודות; ישרים מקבילים ומאונכים; תרגול עצמי לפי נושאים, עם פתרון מפורט.',
             next_h='נקודת חיתוך, משוואה ממעלה שנייה והפרבולה', next_t='ההמשך, לפי מצגת 4 של ד״ר שריג: נקודת החיתוך של שני ישרים, פתרון משוואה ממעלה שנייה, הפרבולה והקודקוד שלה, ונקודות חיתוך בין פונקציות.')
TOTAL_PARTS = 4
_NAVY, _CORAL, _TEAL, _PURP, _GOLD, _GREY = '#1b2d55', '#e0533a', '#087469', '#4f33c9', '#a86703', '#8a93aa'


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

for _f in ('content_l4a.py', 'content_l4b.py', 'content_l4c.py', 'content_l4h.py'):
    exec(R(_f))

# Home practice, after s-home, by topic; the kick shows the topic.
HOME_T = {'hx-pt': 'נקודות וצירים', 'h-pt': 'נקודות וצירים',
          'hx-l': 'משוואת ישר', 'h-l': 'משוואת ישר', 'h-l2': 'משוואת ישר', 'hw-l': 'משוואת ישר',
          'h-pp': 'מקבילים ומאונכים'}
HOME = list(HOME_T)
_by = {x['id']: x for x in SL}
assert all(k in _by for k in HOME), [k for k in HOME if k not in _by]
SL[:] = [x for x in SL if x['id'] not in HOME]
_at = next(i for i, x in enumerate(SL) if x['id'] == 's-home') + 1
for _j, _k in enumerate(HOME):
    _x = _by[_k]
    _x['part'] = 4
    _x['kick'] = 'חלק 4 · תרגול עצמי · ' + HOME_T[_k]
    SL.insert(_at + _j, _x)

# The purpose of every slide, shown beside the part label.
GOAL = {
 's-recap': 'להיזכר במה שלמדנו במפגש 3', 's-recap-try': 'לוודא שהאחוזים והפונקציה זמינים', 's-route': 'לראות את הדרך כולה, ולמה היא חשובה',
 'p-plane': 'להבין איך מגיעים לנקודה: קודם x, אחר כך y', 'p-plot': 'לסמן נקודות בעצמכם, כולל שליליות ועל הצירים', 'p-read': 'לקרוא את שני המספרים של נקודה מהגרף',
 'l-table': 'לראות שהנקודות של המונית מסתדרות על קו ישר', 'l-story': 'לזהות בגרף את ההתחלה ואת קצב העלייה', 'l-def': 'להכיר את הישר ואת שני המספרים שלו',
 'l-lab': 'לגלות בעצמכם מה עושה כל אחד משני המספרים', 'l-rule': 'לקשור את הסימן של השיפוע לכיוון של הישר', 'l-match': 'להתאים משוואה לישר לפי השיפוע והחותך',
 'l-read': 'לקרוא שיפוע וחותך ממשוואה', 'l-pts': 'למצוא נקודה על הישר כש-x ידוע', 'l-pts2': 'למצוא נקודה על הישר כש-y ידוע', 'l-on': 'לבדוק אם נקודה נמצאת על ישר',
 'l-draw': 'לשרטט ישר בעזרת שתי נקודות שלו', 'l-axes': 'למצוא את החיתוך עם ציר y', 'l-axes2': 'למצוא את החיתוך עם ציר x', 'l-try1': 'לתרגל נקודות על ישר וחיתוך עם הצירים',
 'l-slope': 'לחשב שיפוע משתי נקודות', 'l-slopeq': 'לספור את השיפוע על הגרף, בישר שעולה', 'l-slopeq2': 'לספור את השיפוע על הגרף, בישר שיורד', 'l-slopef': 'לחשב שיפוע בנוסחה, גם עם מספרים שליליים', 'l-ps': 'למצוא משוואת ישר לפי נקודה ושיפוע', 'l-pstry': 'לתרגל משוואת ישר לפי נקודה ושיפוע',
 'l-two': 'שלב 1 בשתי נקודות: למצוא את השיפוע', 'l-two2': 'שלב 2 בשתי נקודות: הנוסחה, ובדיקה', 'l-twotry': 'לתרגל משוואת ישר לפי שתי נקודות',
 'l-par': 'להבין מתי ישרים מקבילים', 'l-perp': 'להבין מתי ישרים מאונכים, ואיך מוצאים את השיפוע', 'l-parw': 'למצוא ישר מקביל דרך נקודה', 'l-perpw': 'למצוא ישר מאונך דרך נקודה',
 'l-sort': 'לזהות מקבילים ומאונכים לפי השיפוע', 'l-pptry': 'לתרגל ישר מקביל וישר מאונך דרך נקודה',
 's-rules': 'כל הכללים במקום אחד, לחזרה ולתרגול', 's-split': 'לדעת מה עושים בבית, ובאיזה סדר',
 's-home': 'לבחור נושא לתרגול', 'hx-pt': 'לזהות חיתוך עם ציר שחושב הפוך', 'h-pt': 'לתרגל נקודות וחיתוך עם הצירים',
 'hx-l': 'לזהות סימן שגוי בהצבה של נקודה שלילית', 'h-l': 'לתרגל משוואת ישר לפי נקודה ושיפוע', 'h-l2': 'לתרגל משוואת ישר לפי שתי נקודות', 'hw-l': 'לבנות ישר מסיפור, משני מצבים',
 'h-pp': 'לתרגל מקבילים ומאונכים'}
for _s in SL:
    if _s['kind'] == 'opener': continue
    _s['goal'] = 'לעצור, ולוודא שהעיקר ברור לפני שממשיכים' if _s['id'].startswith('s-sum') else GOAL[_s['id']]
assert not set(GOAL) - {x['id'] for x in SL}, set(GOAL) - {x['id'] for x in SL}
