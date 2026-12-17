# Meeting 4, in deck order. Run through build_deck.py 4 / build_summary.py 4.
# Built 2026-12-10 from Sarig's presentation 3, "הפונקציה הליניארית" (214249), and rebuilt the same day after Shay's review
# ("the graphs are not clear, the activities are not good enough, the build-up is not gradual enough for a weak class"):
# large graphs with every equation on its line (content_l4lib.py: GX and its enlarged view), hands-on work on the graph
# before every rule, and one idea per slide.
# Opening: a short recap of meeting 3. Part 1: the plane and the line y = mx + n. Part 2: the equation of a line, from a
# point and a slope (Sarig's formula y - y1 = m(x - x1)) and from two points. Part 3: the rules, what to do at home, home
# practice. 2026-12-17 (Shay): class stopped before parallel and perpendicular lines; that part is now the opening of meeting 5
# (content_l5a.py), and so is the intersection of two lines (Sarig 3, slide 18).
# Every solution follows Shay's board: the formula, and under every letter its number from the question (qlib line_rows,
# ps_rows, slope_rows); the numbers of the question coloured like their places (slope blue, point 1 green, point 2 orange).
exec(R('content_l3lib.py'))
exec(R('content_l4lib.py'))

LMETA = dict(date='', h1=('הקו הישר:', 'הפונקציה הלינארית'), title='הקו הישר: הפונקציה הלינארית',
             sub='מסמנים נקודות, הופכים טבלה לקו, משנים את השיפוע ואת החותך ורואים מה קורה לישר, ומוצאים את המשוואה שלו. בכל נושא: קודם מתנסים על הגרף, אחר כך הכלל, ואז תרגול.',
             cover='חזרה על מפגש 3; מערכת צירים ונקודות; מטבלה לקו ישר; הפונקציה הלינארית: שיפוע וחותך; נקודות על הישר, שרטוט, וחיתוך עם הצירים; שיפוע משתי נקודות; משוואת ישר לפי נקודה ושיפוע, ולפי שתי נקודות; תרגול עצמי לפי נושאים, עם פתרון מפורט.',
             next_h='מקבילים ומאונכים, משוואה ממעלה שנייה והפרבולה', next_t='פותחים בישרים מקבילים ומאונכים ובנקודת החיתוך של שני ישרים. אחר כך, לפי מצגת 4 של ד״ר שריג: פתרון משוואה ממעלה שנייה, והפרבולה.')
TOTAL_PARTS = 3
_NAVY, _CORAL, _TEAL, _PURP, _GOLD, _GREY = '#1b2d55', '#e0533a', '#087469', '#4f33c9', '#a86703', '#8a93aa'


for _f in ('content_l4a.py', 'content_l4b.py', 'content_l4c.py', 'content_l4h.py'):
    exec(R(_f))

# Home practice, after s-home, by topic; the kick shows the topic.
HOME_T = {'hx-pt': 'נקודות וצירים', 'h-pt': 'נקודות וצירים',
          'hx-l': 'משוואת ישר', 'h-l': 'משוואת ישר', 'h-l2': 'משוואת ישר', 'hw-l': 'משוואת ישר'}
HOME = list(HOME_T)
_by = {x['id']: x for x in SL}
assert all(k in _by for k in HOME), [k for k in HOME if k not in _by]
SL[:] = [x for x in SL if x['id'] not in HOME]
_at = next(i for i, x in enumerate(SL) if x['id'] == 's-home') + 1
for _j, _k in enumerate(HOME):
    _x = _by[_k]
    _x['part'] = 3
    _x['kick'] = 'חלק 3 · תרגול עצמי · ' + HOME_T[_k]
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
 's-rules': 'כל הכללים במקום אחד, לחזרה ולתרגול', 's-split': 'לדעת מה עושים בבית, ובאיזה סדר',
 's-home': 'לבחור נושא לתרגול', 'hx-pt': 'לזהות חיתוך עם ציר שחושב הפוך', 'h-pt': 'לתרגל נקודות וחיתוך עם הצירים',
 'hx-l': 'לזהות סימן שגוי בהצבה של נקודה שלילית', 'h-l': 'לתרגל משוואת ישר לפי נקודה ושיפוע', 'h-l2': 'לתרגל משוואת ישר לפי שתי נקודות', 'hw-l': 'לבנות ישר מסיפור, משני מצבים'}
for _s in SL:
    if _s['kind'] == 'opener': continue
    _s['goal'] = 'לעצור, ולוודא שהעיקר ברור לפני שממשיכים' if _s['id'].startswith('s-sum') else GOAL[_s['id']]
assert not set(GOAL) - {x['id'] for x in SL}, set(GOAL) - {x['id'] for x in SL}
