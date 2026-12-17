# Shared PDF printing: David font, A4, headless Chrome. The fonts are not committed (../../iit-build/fonts).
import os, shutil, subprocess, tempfile
H = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(H, '..', '..', 'iit-build', 'fonts')
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
SITE = 'https://shaytsaban.github.io/quantitative-methods-in-management/'
CR1 = 'קרדיט לתכנים עצמם וליצירת תוכן הקורס: ד״ר אסף שריג'
CR2 = 'קרדיט לעיצוב הפדגוגי, ההמחשות, הדוגמאות, בניית המצגת ותהליך הלמידה: ד״ר שי צבאן'
BASE = '''
@font-face{font-family:"David";src:url("david.ttf");font-weight:400}
@font-face{font-family:"David";src:url("davidbd.ttf");font-weight:700}
@page{size:A4;margin:15mm;@bottom-center{content:counter(page);font-family:"David";font-size:10pt;color:#5d6a86}}
:root{--ink:#16213a;--navy:#1b2d55;--navy2:#1b2d55;--coral:#ff6a4d;--mut:#5d6a86;--line:#d9d2c3;--inc:#25a65f;--incbg:#dcf5e6}
*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
html{direction:rtl}
body{font-family:"David";font-size:11.8pt;line-height:1.32;color:var(--ink);margin:0}
.n,.m{direction:ltr;unicode-bidi:isolate}
.m{white-space:nowrap;font-weight:700}
.m i,.eq i{font-family:"Times New Roman",Times,serif;font-style:italic;font-size:1.06em}
.mh{unicode-bidi:isolate;direction:rtl}
sup,sub{font-size:.68em;line-height:0}
.eq{direction:ltr;unicode-bidi:isolate;text-align:left;font-size:12.6pt;margin:.8mm 0;white-space:nowrap;font-weight:700}
.k1{color:#c4421f}.k2{color:#087469}.k3{color:#4f33c9}.k4{color:#a86703}
h1{font-size:17pt;color:var(--navy);margin:5mm 0 2.5mm;padding-bottom:1.5mm;border-bottom:.8mm solid var(--coral);font-weight:700;break-after:avoid}
h3{font-size:12.8pt;color:var(--navy);margin:3.4mm 0 1mm;font-weight:700;break-after:avoid}
p{margin:0 0 1.2mm}
ul,ol{margin:0 0 1.6mm;padding-right:6mm}li{margin-bottom:.5mm}
table{border-collapse:collapse}tr{break-inside:avoid}
.hd{background:linear-gradient(160deg,#0f1b33 0%,#1b2d55 60%,#27447f 100%);color:#fff;border-radius:3mm;padding:6mm 8mm;margin-bottom:4mm}
.hd .k{color:#7fe3d6;font-weight:700;font-size:12pt}.hd h1.t{color:#fff;margin:1.5mm 0 1mm;font-size:24pt;border:0;padding:0}.hd .s{color:#d6e0f7;font-size:13.5pt}.hd .cr{color:#ffd37a;font-size:10.6pt;margin-top:2mm;line-height:1.4}
.note{background:#eef2ff;border-right:1.2mm solid var(--navy);border-radius:1mm;padding:1.2mm 2.6mm;font-size:11pt;margin:1.5mm 0;break-inside:avoid}
.url{direction:ltr;unicode-bidi:isolate;font-family:Arial,sans-serif;font-size:10pt;color:var(--navy)}
'''


def to_pdf(page, out, budget=8000):
    for bad in ('—', '־', '–', '…'):
        assert bad not in page, 'forbidden character ' + bad
    d = tempfile.mkdtemp(dir=os.environ.get('TMPDIR'))
    for f in ('david.ttf', 'davidbd.ttf'): shutil.copy(os.path.join(FONTS, f), d)
    p = os.path.join(d, 'p.html'); open(p, 'w', encoding='utf8').write(page)
    out = os.path.abspath(out); os.makedirs(os.path.dirname(out), exist_ok=True)
    for k in range(3):
        try:
            subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-sandbox', f'--user-data-dir={d}/p{k}', '--no-pdf-header-footer', f'--virtual-time-budget={budget}', f'--print-to-pdf={out}', 'file://' + p], capture_output=True, timeout=240)
            if os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(p): break
        except subprocess.TimeoutExpired:
            subprocess.run(['pkill', '-f', f'{d}/p{k}'], capture_output=True)   # only this print job's own Chrome
            print('  print timed out, retrying', k + 1)
    shutil.rmtree(d, True)
    import fitz
    doc = fitz.open(out); txt = ''.join(pg.get_text() for pg in doc)
    print(os.path.basename(out), 'pages', len(doc), 'bytes', os.path.getsize(out), 'fonts', sorted({f[3].split('+')[-1] for pg in doc for f in pg.get_fonts()}), 'bad chars', [c for c in '—־–…' if c in txt])

# The board map of meeting 3 on (qlib.TMAP): the template in words, arrows, the numbers of the question, then decimals.
# Only the booklet and the summaries from meeting 3 on add it, so the older PDFs keep their exact CSS.
TMAP_CSS = '''
.tmap{display:grid;width:max-content;max-width:100%;margin:1.2mm auto;align-items:center;justify-items:center;font-size:12.4pt;font-weight:700;color:#1b2d55;direction:ltr;break-inside:avoid}
.tmap .tc{padding:.5mm 1.2mm;line-height:1.2;white-space:nowrap}.tmap .tc.tmo{padding:.5mm .5mm}
.tmap .tc.tw{font-size:10.6pt;border-radius:2mm;padding:.7mm 2mm;margin:0 .5mm;white-space:normal;max-width:30mm;text-align:center;line-height:1.1}
.tmap .ta{font-size:11pt;line-height:1;padding:0}
.tmap .tnote{justify-self:start;font-size:9.6pt;color:#5d6a86;max-width:38mm;min-width:20mm;line-height:1.2;padding-left:3mm;white-space:normal;text-align:right;direction:rtl}
.tmap .tml{font-size:9.6pt;max-width:30mm;text-align:center;line-height:1.15;white-space:normal;padding:0 .5mm .5mm;direction:rtl}
.tmap .k-g{color:#22741f}.tmap .tc.tw.k-g{background:#dcf5d1;box-shadow:inset 0 0 0 .4mm #7cc46a}
.tmap .k-b{color:#1f56b3}.tmap .tc.tw.k-b{background:#dde9ff;box-shadow:inset 0 0 0 .4mm #7aa6ee}
.tmap .k-p{color:#5b35c4}.tmap .tc.tw.k-p{background:#ece4ff;box-shadow:inset 0 0 0 .4mm #a68cf0}
.tmap .k-o{color:#b5600b}.tmap .tc.tw.k-o{background:#ffe6c7;box-shadow:inset 0 0 0 .4mm #f0ae5a}
.tmap .k-t{color:#087469}.tmap .tc.tw.k-t{background:#d9f3ef;box-shadow:inset 0 0 0 .4mm #6cc7ba}
.tmap .k-n{color:#8a93aa}
.tmap .hlb{background:#c9f0b4}.tmap .hlL{border-radius:2mm 0 0 2mm}.tmap .hlR{border-radius:0 2mm 2mm 0}.tmap .hlL.hlR{border-radius:2mm}
.hl{border-radius:1mm;padding:0 .8mm;font-weight:700}.hl-g{background:#dcf5d1;color:#22741f}.hl-b{background:#dde9ff;color:#1f56b3}.hl-p{background:#ece4ff;color:#5b35c4}.hl-o{background:#ffe6c7;color:#b5600b}.hl-t{background:#d9f3ef;color:#087469}
.kG{color:#22741f}.kO{color:#b5600b}.kB{color:#1f56b3}.kP{color:#5b35c4}.kT{color:#087469}
.tmap .frac{font-size:.92em}
.row .tmap .tnote{display:none}
'''

# the square root of qlib ({r|...}) and the joint subscript of the two solutions (meeting 5 on)
ROOT_CSS = '''
.rt{display:inline-flex;align-items:stretch;white-space:nowrap}.rt .rs{flex:none;width:.5em;align-self:stretch;overflow:visible;margin-left:.06em}
.rt .rb{align-self:baseline;border-top:.075em solid currentColor;padding:.06em .12em 0 .1em}
.s12{font-size:.64em;line-height:0;vertical-align:-.3em;padding-right:.1em}.eq.tqe{text-align:center;font-size:13.4pt}
'''
