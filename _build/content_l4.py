# Meeting 4, in deck order. Run through build_deck.py 4 / build_summary.py 4.
# DRAFT, built 2026-12-03 from the second half of meeting 3's plan, which class did not reach (meeting 3 stopped after the
# substitution in a function, slide 21): domain and range, the straight line, parallel and perpendicular lines, intersection
# points. The syllabus topic of meeting 4 (the quadratic equation and the parabola) is not built yet.
exec(R('content_l3lib.py'))

LMETA = dict(date='', h1=('פונקציות, הקו הישר', 'ונקודות חיתוך'), title='פונקציות, הקו הישר ונקודות חיתוך',
             sub='תחום הגדרה וטווח. הקו הישר: שיפוע, משוואה משתי נקודות, מקבילים ומאונכים, ונקודת חיתוך של שני ישרים. כל נושא נפתח בדוגמה, ומגיע לכלל רק אחריה.',
             cover='חזרה על מפגש 3; פונקציה או לא; תחום הגדרה וטווח; הפונקציה הלינארית: שיפוע ונקודת חיתוך עם ציר y, חיתוך עם הצירים, משוואת ישר דרך שתי נקודות, ישרים מקבילים ומאונכים; נקודת חיתוך של שני ישרים; תרגול עצמי לפי נושאים, עם פתרון מפורט.',
             next_h='משוואה ממעלה שנייה, והפרבולה', next_t='מהקו הישר אל הפרבולה: פתרון משוואה ממעלה שנייה, נקודות החיתוך של פרבולה עם הצירים, הקודקוד שלה, וחיתוך בין שתי פרבולות.')
TOTAL_PARTS = 4

for _f in ('content_l4a.py', 'content_l4b.py', 'content_l4c.py', 'content_l4h.py'):
    exec(R(_f))

# Home practice, after s-home, by topic; the kick shows the topic.
HOME_T = {'h-d': 'תחום הגדרה',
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
    _x['part'] = 4
    _x['kick'] = 'חלק 4 · תרגול עצמי · ' + HOME_T[_k]
    SL.insert(_at + _j, _x)

# The purpose of every slide, shown beside the part label.
GOAL = {
 's-recap': 'להיזכר במה שלמדנו במפגש 3', 's-recap-try': 'לוודא שהאחוזים והפונקציה זמינים', 's-role': 'לדעת מה כל נושא משרת בהמשך', 's-route': 'לראות את הדרך כולה',
 'f-is': 'להבחין בין פונקציה למה שאינו פונקציה', 'f-domain': 'למצוא אילו מספרים אסור להציב', 'f-range': 'להבין מה הפונקציה יכולה לתת', 'f-dtry': 'לתרגל תחום הגדרה', 'f-rmc': 'לבדוק שהטווח ברור',
 'l-story': 'לראות שהמונית היא קו ישר, ולקרוא ממנו שני מספרים', 'l-def': 'להכיר את שני המספרים שקובעים קו ישר: m ו-n', 'l-read': 'לקרוא שיפוע ו-n ממשוואה',
 'l-axes': 'לשרטט ישר בעזרת החיתוך עם הצירים', 'l-slope': 'לחשב שיפוע משתי נקודות', 'l-two': 'למצוא משוואת ישר משתי נקודות, בארבעה שלבים', 'l-try': 'לתרגל משוואת ישר משתי נקודות',
 'l-par': 'למצוא ישר מקביל דרך נקודה', 'l-perp': 'למצוא ישר מאונך דרך נקודה', 'l-sort': 'לזהות מקבילים ומאונכים לפי השיפוע', 'l-try2': 'לתרגל ישרים מקבילים ומאונכים',
 'i-story': 'למצוא נקודת חיתוך בשיטת ההצבה', 'i-try': 'לתרגל נקודת חיתוך',
 's-rules': 'כל הכללים במקום אחד, לחזרה ולתרגול', 's-split': 'לדעת מה עושים בבית, ובאיזה סדר', 'x-1': 'לבדוק לבד: נקודת איזון כנקודת חיתוך', 'x-2': 'לבדוק לבד: קו ישר מסיפור',
 's-home': 'לבחור נושא לתרגול', 'h-d': 'לתרגל תחום הגדרה', 'hx-l': 'לזהות שיפוע שחושב הפוך', 'h-l': 'לתרגל משוואת ישר משתי נקודות', 'h-l2': 'לתרגל חיתוך עם הצירים',
 'h-pp': 'לתרגל מקבילים ומאונכים', 'hx-i': 'לזהות סימן שלא התהפך בהעברת אגף', 'h-i': 'לתרגל נקודות חיתוך', 'hw-i': 'לפתור בעיה מילולית בעזרת נקודת חיתוך'}
for _s in SL:
    if _s['kind'] == 'opener': continue
    _s['goal'] = 'לעצור, ולוודא שהעיקר ברור לפני שממשיכים' if _s['id'].startswith('s-sum') else GOAL[_s['id']]
assert not set(GOAL) - {x['id'] for x in SL}, set(GOAL) - {x['id'] for x in SL}
