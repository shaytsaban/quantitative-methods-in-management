# Meeting 3, in deck order. Run through build_deck.py 3 / build_summary.py 3.
# Built 2026-11-26. At the academic supervisor's request percentages are TAUGHT in class (part 1), and inequalities are not
# taught for now (content_later_ineq.py).
# Rebuilt 2026-12-03 after class (taught 3.12.2026 up to and including slide 21, the substitution in a function): parts 1
# and 2 follow Shay's board annotations; everything after slide 21 (domain and range, the straight line, parallel and
# perpendicular lines, intersection points) moved to meeting 4 (content_l4*.py). Part 3 is new: many exercises on what was
# taught, each solved the way he solved on the board (content_l3p.py). Part 4: the rules, what to do at home, home practice.
# His board, 3.12.2026, applied on every solution here:
#  - first the template IN WORDS (מחיר מקורי · (1 ± p/100) = מחיר חדש), then, under every word, its number from the
#    question (arrows down), then the same line with every factor as a decimal, then solve; the answer boxed;
#  - the numbers of the question are coloured like their places in the template (1,000 green, 1,200 orange, the factor blue);
#  - two changes: first month by month, then the same in one line, then in decimals (400·1.2·1.1 = 528);
#  - a function from a story: the sentence in words (עלות = סכום קבוע + עלות לקילומטר · מספר הקילומטרים), and the
#    symbols under it: f(x) = 10 + 4·x;
#  - substitution written in full: f(-2) = 3·(-2) - 2 = -6 - 2 = -8; f(x) = 13 becomes the equation 3x - 2 = 13.
# Lessons from meeting 2 still hold: no expression "in the air", one technique per task, the operation beside the line.
exec(R('content_l3lib.py'))

LMETA = dict(date='', h1=('אחוזים,', 'ומושג הפונקציה'), title='אחוזים, ומושג הפונקציה',
             sub='אחוזים: מקדם שינוי, שינויים ברצף, שיעור שינוי ומחיר מקורי. פונקציה: מהמילים אל הנוסחה, הצבה, וחזרה ממנה למשוואה. כל שאלה נפתרת באותה דרך: התבנית במילים, ומתחתיה המספרים.',
             cover='חזרה על מפגש 2; אחוזים: אחוז מסכום, מקדם שינוי, שני שינויים ברצף, שיעור שינוי ומחיר מקורי בעזרת משוואה; מושג הפונקציה: מסיפור לנוסחה, הצבה, ומשוואה כשהערך ידוע; תרגול מודרך עם פתרון מלא לכל תרגיל; תרגול עצמי לפי נושאים.',
             next_h='פונקציות, הקו הישר ונקודות חיתוך', next_t='מפגש 4 ממשיך מהפונקציה: תחום הגדרה וטווח, הקו הישר והשיפוע שלו, משוואת ישר משתי נקודות, ונקודת החיתוך של שני ישרים.')
TOTAL_PARTS = 4

for _f in ('content_l3a.py', 'content_l3b.py', 'content_l3p.py', 'content_l3c.py', 'content_l3h.py'):
    exec(R(_f))

# Home practice, after s-home, by topic; the kick shows the topic.
HOME_T = {'hx-p': 'אחוזים', 'h-p': 'אחוזים', 'h-p2': 'אחוזים',
          'hx-f': 'פונקציות', 'h-f': 'פונקציות'}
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
 's-recap': 'להיזכר בטכניקות של מפגש 2 שנשתמש בהן היום', 's-recap-try': 'לוודא שהטכניקות של מפגש 2 זמינות', 's-role': 'לדעת מה כל נושא משרת בהמשך', 's-route': 'לראות את הדרך כולה',
 'pc-def': 'להבין מהו אחוז, ולחשב אחוז מסכום', 'pc-of': 'לחשב אחוז מסכום, בכמה סכומים', 'pc-up': 'להבין מאיפה בא מקדם השינוי', 'pc-fac': 'לתרגם עלייה או ירידה למקדם',
 'pc-two': 'לחשב שני שינויים ברצף, בתבנית', 'pc-mc': 'לגלות למה אחוזים לא מתבטלים זה בזה', 'pc-change': 'למדוד בכמה אחוזים השתנה מחיר', 'pc-try': 'לתרגל שיעור שינוי, בעלייה ובירידה',
 'pc-back': 'למצוא מחיר מקורי בעזרת משוואה', 'pc-btry': 'לפתור לבד: מחיר מקורי אחרי שני שינויים', 'pc-cuc': 'לפתור לבד: מחיר לפני שתי עליות',
 'f-story': 'לכתוב סיפור במילים, ומתחתיו נוסחה', 'f-def': 'להכיר את המילה פונקציה ואת הסימון f(x)', 'f-try': 'להציב בפונקציה, ולחזור ממנה למשוואה',
 't-tmpl': 'לראות את כל התבניות של היום במקום אחד',
 'tx-a1': 'לחשב מחיר אחרי הנחה, בתבנית', 'tx-a2': 'לתרגל מחיר אחרי שינוי אחד', 'tx-b1': 'לחשב עלייה ואחריה ירידה', 'tx-b2': 'לתרגל ריבית שנתיים, וירידה ועלייה',
 'tx-b3': 'לחשב שתי העלאות, ואת השינוי הכולל', 'tx-c1': 'לחשב שיעור עלייה', 'tx-c2': 'לתרגל שיעור ירידה, ושינוי כולל', 'tx-d1': 'למצוא מחיר לפני התייקרות',
 'tx-d2': 'לתרגל מחיר לפני הנחה ולפני העלאה', 'tx-e1': 'למצוא מחיר מקורי אחרי שתי ירידות', 'tx-e2': 'למצוא מחיר מקורי אחרי עלייה וירידה',
 'tx-f1': 'לכתוב פונקציה מסיפור, ולהציב בה', 'tx-f2': 'לכתוב פונקציה מסיפור, ולפתור משוואה', 'tx-g1': 'להציב בפונקציה, גם מספר שלילי', 'tx-g2': 'להציב בפונקציה עם חזקה',
 'tx-h1': 'לחזור מהמחיר אל המרחק', 'tx-h2': 'למצוא x כשהערך של הפונקציה ידוע', 'tx-i1': 'לחבר פונקציה ואחוזים בשאלה אחת',
 's-rules': 'כל הכללים במקום אחד, לחזרה ולתרגול', 's-split': 'לדעת מה עושים בבית, ובאיזה סדר',
 's-home': 'לבחור נושא לתרגול', 'hx-p': 'לזהות אחוז שנלקח מהמחיר הלא נכון', 'h-p': 'לתרגל אחוזים, מהקל אל הקשה', 'h-p2': 'לתרגל שינויים ברצף ומחיר מקורי',
 'hx-f': 'לזהות סימן שגוי בהצבה של מספר שלילי', 'h-f': 'לתרגל הצבה ומשוואה'}
for _s in SL:
    if _s['kind'] == 'opener': continue
    _s['goal'] = 'לעצור, ולוודא שהעיקר ברור לפני שממשיכים' if _s['id'].startswith('s-sum') else GOAL[_s['id']]
assert not set(GOAL) - {x['id'] for x in SL}, set(GOAL) - {x['id'] for x in SL}
