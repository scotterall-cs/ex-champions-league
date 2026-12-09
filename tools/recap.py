# -*- coding: utf-8 -*-
"""Generates a weekly recap page. Edit the WEEK block, run, push."""
import io, os
# --- repo-relative output (works locally and in the cloud routine) -----------
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent      # repo root
def publish(name, body):
    """Write a full standalone document to <repo>/<name>."""
    head = ('<!doctype html>\n<html lang="en" data-theme="dark">\n<head>\n'
            '<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<meta name="robots" content="noindex, nofollow">\n')
    if body.lstrip().startswith("<!doctype"):
        doc = body
    else:
        i = body.index("</style>") + len("</style>")
        doc = head + body[:i] + "\n</head>\n<body>\n" + body[i:] + "\n</body>\n</html>\n"
    p = ROOT / name
    p.write_text(doc, encoding="utf-8")
    print("  wrote", p.name, p.stat().st_size, "bytes")
    return p
E,T = "11","12"

WEEK = 13
SEASON = "2026"
DATED = "8 December 2026"

# The standfirst under the headline. It was hardcoded in the template until week
# 10, so weeks 7, 8, 9 and 10 all shipped with week 6's sentence under their own
# headline. It now reads the same one-line summary that drives the index card,
# from tools/weeks.json, so the page and the index can never disagree again.
import json as _json
_WEEKS = _json.loads((ROOT / "tools" / "weeks.json").read_text(encoding="utf-8"))["weeks"]
SUB = _WEEKS.get(str(WEEK))
assert SUB, "tools/weeks.json has no summary for week %d - add it before building" % WEEK

# winner, w_pts, loser, l_pts, cross-class?
GAMES = [
 ("YoSoyFiesta",139.22,"scert",95.86,False),
 ("Uncle Rico",119.62,"Cooking With Friends",111.58,True),
 ("Kids College Funds",110.82,"maxhagler",110.16,True),
 ("Team bxkeegan",98.34,"Table Smashers",72.08,True),
 ("Win One for the Lipper",92.00,"The Skin",83.38,True),
 ("vaught12",84.30,"Roughnecks",70.40,True),
]
CLASSOF={"Table Smashers":T,"maxhagler":T,"The Skin":T,"vaught12":T,"Cooking With Friends":T,
 "Kids College Funds":E,"scert":E,"Roughnecks":E,"YoSoyFiesta":E,"Uncle Rico":E,
 "Win One for the Lipper":E,"Team bxkeegan":E}
STAND=[("maxhagler",10,3,1631.00,1323.68,1903.64),
 ("Uncle Rico",10,3,1411.96,1224.72,1496.26),
 ("Kids College Funds",9,4,1418.54,1316.08,1657.50),
 ("YoSoyFiesta",7,6,1461.54,1330.50,1625.68),
 ("vaught12",7,6,1336.58,1254.58,1522.48),
 ("Team bxkeegan",7,6,1210.12,1224.14,1357.54),
 ("The Skin",6,7,1361.84,1359.10,1434.64),
 ("Table Smashers",6,7,1360.62,1310.92,1503.92),
 ("Cooking With Friends",5,8,1356.76,1376.54,1510.76),
 ("Win One for the Lipper",5,8,1043.94,1242.54,1210.66),
 ("scert",4,9,1282.18,1484.00,1430.24),
 ("Roughnecks",2,11,1070.26,1498.54,1227.06)]
EFF=[("scert",98.5,1.46),
 ("Uncle Rico",98.1,2.30),
 ("Team bxkeegan",97.1,2.90),
 ("The Skin",97.0,2.60),
 ("YoSoyFiesta",94.1,8.70),
 ("Kids College Funds",93.6,7.54),
 ("Win One for the Lipper",92.7,7.20),
 ("Cooking With Friends",89.6,12.90),
 ("vaught12",89.5,9.84),
 ("Roughnecks",88.1,9.50),
 ("maxhagler",84.6,20.04),
 ("Table Smashers",81.3,16.60)]
TOP=[(34.40,"Justin Jefferson","WR","YoSoyFiesta"),
 (29.32,"Brock Purdy","QB","Uncle Rico"),
 (27.70,"Carnell Tate","WR","YoSoyFiesta"),
 (27.50,"Pat Bryant","WR","scert"),
 (27.40,"Rome Odunze","WR","Team bxkeegan")]
DUDS=[(-0.20,"Rico Dowdle","RB","scert"),
 (0.00,"Sam Roush","TE","Roughnecks"),
 (0.00,"Tee Higgins","WR","Cooking With Friends"),
 (0.40,"Jayden Daniels","QB","vaught12")]
TRADES=[(1,"Armstrong","",0.00,"2026 R9; 2026 R10","Dan","",0.00,"2026 R11; 2026 R8"),
 (8,"Max","Sam LaPorta (TE); George Pickens (WR); Vikings (DEF)",170.30,"2027 R11; 2027 R14","Joe","Keon Coleman (WR); TreVeyon Henderson (RB); Browns (DEF)",8.40,"2027 R4; 2027 R6"),
 (11,"Sam","Garrett Wilson (WR)",14.80,"","Greg","Mike Evans (WR)",32.20,"2027 R3"),
 (11,"Sam","Josh Allen (QB)",42.38,"","Greg","Brock Purdy (QB)",51.52,"2027 R2"),
 (12,"Sam","",0.00,"2027 R14; 2027 R15","Greg","",0.00,""),
 (12,"Scott","Rico Dowdle (RB)",5.70,"2027 R5","Greg","Kenneth Walker III (RB)",17.50,"2027 R9"),
 (12,"Tyler","Bhayshul Tuten (RB)",0.00,"2027 R2","Armstrong","Amon-Ra St. Brown (WR)",27.20,"2027 R4")]
STORIES = [
 ("&#127891;","&rsquo;11 take the rivalry by three","The class war",
  "Five cross-class games, and <b>&rsquo;11 won four of them</b>. Tom over Sam, Brian over Tyler, Greg over "
  "Detrick and Armstrong over Max. &rsquo;12&rsquo;s single win was Taylor over Joe. "
  "A fortnight ago this was level at 63 apiece. It is now <b>67&ndash;64</b> to &rsquo;11, a three-game lead "
  "and the widest it has been since week nine, and &rsquo;11 outscored &rsquo;12 by <b>103.75 to 92.30</b> per team "
  "on the day. One bad Sunday and twelve seasons of parity is suddenly a gap."),
 ("&#128072;","Armstrong beats Max by nought point six six","Kids College Funds",
  "<b>110.82 to 110.16.</b> The <b>second-closest game of the season</b>, behind only the 0.10 in week two, "
  "and it ends Max&rsquo;s five-game winning run the week after he scored 189.12. "
  "The detail that will keep Max up: he set only <b>84.6% of his lineup and left 20.04 on the bench</b>. "
  "His optimal was 130.20. He did not lose this by 0.66, he lost it by twenty."),
 ("&#129351;","Greg draws level at the top","Uncle Rico",
  "Greg beat Detrick <b>119.62 to 111.58</b> and is <b>10&ndash;3</b>, tied with Max for first. "
  "<b>Brock Purdy threw up 29.32 for him</b>, the second-highest individual score anyone posted this week. "
  "He has won two straight after losing three, holds two other managers&rsquo; picks, and has conceded "
  "<b>1224.72</b>, second-fewest in the league by barely half a point. "
  "Everything keeps going Greg&rsquo;s way and some of it he has arranged himself."),
 ("&#128201;","Tyler sets the worst lineup of the week","Table Smashers",
  "Brian beat him <b>98.34 to 72.08</b>. Tyler managed <b>81.3% efficiency</b>, the worst of the twelve, and "
  "left 16.60 on the bench &mdash; which for the best career lineup manager in this league is close to "
  "heresy. He is 6&ndash;7 and has lost three of five. "
  "72.08 is his lowest of the season, and a man with a 1503.92 season optimal has no business near that number."),
]
# ---------------------------------------------------------------------------
# THE ROUGHNECKS CORNER — recurring feature, do not drop.
# A highlighted box about Joe (Roughnecks), written warm and tongue-in-cheek.
# Started week 4 2026 at his request; the group liked it, so it runs every week.
# Rules:
#   - Always about Joe, win or lose. If he wins, celebrate it properly.
#   - Every number must be real. Pull his week-over-week score, his league rank
#     that week, his lineup efficiency, and his margin, and lead with whichever
#     genuinely flatters him.
#   - Keep the "By request" tag — it is what stops it reading as pity.
#   - If a week offers nothing kind, say so plainly and briefly rather than
#     inventing a positive. Do not fabricate a silver lining.
# Set CALLOUT = None only if the feature is explicitly retired.
# ---------------------------------------------------------------------------
CALLOUT = ("&#129746;","The Roughnecks corner","By request",
 "<p>Taylor beat Joe <b>84.30 to 70.40</b> and that is eleven defeats in thirteen. "
 "Joe set 88.1% of his lineup, which is not the problem; the problem is that his best possible score this "
 "week was 79.90 and it would still have lost. "
 "He has now had <b>1498.54</b> points thrown at him, fourteen more than anyone else in the "
 "league has faced, and this week his career average dipped under a hundred for the first time, to "
 "<b>99.32</b>. "
 "The corner has said all season that the fixtures were doing this to him. They are still doing it. "
 "Two games left, and the only thing still available is spoiling somebody else&rsquo;s season. "
 "Armstrong is next. Go and ruin it.</p>")
SELLOUT = ("&#128184;","The sellout watch","New this week",
 '<p>A new section, by request of the man it is about. Sam is <b>6&ndash;7</b>. Three weeks ago he mortgaged '
 '2027 to win now. Here is the now.</p>'
 '<div class="sledger">'
 '<span class="sl">Players Sam sent Greg have scored</span><span class="sv">83.72</span>'
 '<span class="sl">Players Sam got back have scored</span><span class="sv">57.18</span>'
 '<span class="sl net">The deal, so far</span><span class="sv net">&minus;26.54</span>'
 '</div>'
 '<p>It was 12.50 underwater last week. It has <b>more than doubled in seven days</b>. '
 'And the man he sold, <b>Brock Purdy, posted 29.32 on Sunday &mdash; the second-highest score in the entire '
 'league</b> &mdash; in Greg&rsquo;s lineup, while Greg climbed to 10&ndash;3 and first place. '
 'Sam has lost two straight since.</p>'
 '<p>Here is the genuinely humbling part. Sam set <b>97.0% of his optimal lineup this week, fourth-best in '
 'the league</b>. He is managing fine. There is simply less to manage. He traded the points away and kept '
 'the decisions.</p>'
 '<p>And it did not start with the trade. Over three seasons Sam is <b>17&ndash;24</b>, tenth of twelve on '
 'wins, ninth of twelve on lineup efficiency, and has abandoned <b>556.6</b> points on his own bench, the '
 'fourth-most in the league. The trade did not make him bad at this. It removed the alibi.</p>')
PLAYOFFS = ("The playoff picture",
 '<p class="sub-h">Six of the twelve go through, seeded on record with points for breaking ties. '
 'Week 14 is the last regular-season week; the playoffs start in week 15. '
 '<b>Four teams are already in, four are already out, and four are left fighting over two places.</b></p>',
 [
  ("in","maxhagler","10&ndash;3",1631.00,
   "Clinched. Top seed unless Greg wins and he does not &mdash; and he is 219 points clear on the tiebreak anyway."),
  ("in","Uncle Rico","10&ndash;3",1411.96,
   "Clinched. Level with Max on record, behind on points for, so the top seed needs results."),
  ("in","Kids College Funds","9&ndash;4",1418.54,
   "Clinched. Nobody below can reach nine wins."),
  ("in","YoSoyFiesta","7&ndash;6",1461.54,
   "In, barring absurdity. Even at 7&ndash;7 he is <b>99.70 points of tiebreak clear</b> of Sam, "
   "the nearest side that can draw level on record."),
  ("bubble","vaught12","7&ndash;6",1336.58,
   "<b>Beat Greg and he is in.</b> Lose and he needs Sam and Tyler to slip, because both are above him on points for."),
  ("bubble","Team bxkeegan","7&ndash;6",1210.12,
   "<b>Beat Dan and he is in.</b> Lose and it gets bleak: 1210.12 is the lowest of the four, so every tie goes against him."),
  ("bubble","The Skin","6&ndash;7",1361.84,
   "<b>Must beat Scott.</b> Then he is in unless <b>both</b> Taylor and Brian win. Highest points for of anyone outside the six."),
  ("bubble","Table Smashers","6&ndash;7",1360.62,
   "<b>Must beat Max</b>, the league leader. Then he needs Sam to lose, or both Taylor and Brian to lose."),
  ("out","Cooking With Friends","5&ndash;8",1356.76,
   "Eliminated. Six wins cannot catch six teams already guaranteed seven."),
  ("out","Win One for the Lipper","5&ndash;8",1043.94,"Eliminated."),
  ("out","scert","4&ndash;9",1282.18,
   "Eliminated, with 1282.18 scored &mdash; more than two teams who finish above him."),
  ("out","Roughnecks","2&ndash;11",1070.26,
   "Eliminated a while ago. Playing for damage, as the corner has already instructed."),
 ],
 '<p class="pf-note"><b>The one that decides it:</b> Dan plays Brian, so one of the two 7&ndash;6 sides is '
 'guaranteed a win and a place. The other three bubble teams are then scrapping over what is left. '
 'And be careful with the tiebreak &mdash; <b>Sam leads Tyler by 1.22 points</b> across thirteen weeks, so if '
 'they both win and finish level, the last place is settled by whoever scores more on Sunday afternoon. '
 'Everything above uses points for as it stands today; week 14 adds to it.</p>')
NEXTWEEK = [
 ("The Skin","scert","Sam 6&ndash;7 vs Scott 4&ndash;9",
  "The two saddest stories in the league, cross-class, with &rsquo;11 three clear. Sam has lost two straight "
  "and has no picks left to trade. Scott is 4&ndash;9 despite scoring <b>1282.18</b>, more than two teams "
  "with better records, and has conceded 1484.00. Somebody has to win it. Neither looks like they want to."),
 ("vaught12","Uncle Rico","Taylor 7&ndash;6 vs Greg 10&ndash;3",
  "Cross-class and it matters: &rsquo;11 lead 67&ndash;64 and three cross-class games next week. "
  "Greg is tied for first and has the fewest points against in the league. "
  "Taylor has won two of four and nobody has noticed."),
 ("Table Smashers","maxhagler","Tyler 6&ndash;7 vs Max 10&ndash;3",
  "Max has just lost by 0.66 with twenty points on his bench; Tyler has just set the worst lineup of the "
  "week. Both &rsquo;12, so the rivalry sits this one out, which is probably a mercy given how &rsquo;12 "
  "played on Sunday."),
 ("Kids College Funds","Roughnecks","Armstrong 9&ndash;4 vs Joe 2&ndash;11",
  "Armstrong has just beaten the best team in the league by 0.66 and is 9&ndash;4. Joe is 2&ndash;11 with "
  "nothing to play for but damage. The corner has already told him what to do about it."),
]
CLASS_WK=(1,4); CLASS_PPG=(92.30,103.75); CLASS_SEASON=(23,20); CLASS_ALLTIME=(64,67)


# Class-war captions are DERIVED, never typed. A hardcoded "gap is down to four"
# survived three weeks of regeneration before anyone noticed. Do not hardcode these.
_W={1:"one",2:"two",3:"three",4:"four",5:"five",6:"six",7:"seven",8:"eight",9:"nine",10:"ten"}
def _gapword(n): return _W.get(abs(n), str(abs(n)))

def _nextweek_caption():
    n=sum(1 for a,b,_,_ in NEXTWEEK if CLASSOF.get(a)!=CLASSOF.get(b))
    # NEXTWEEK only features a subset; count across thefull schedule instead
    n=NEXTWEEK_CROSS
    w={0:"None",1:"One",2:"Two",3:"Three",4:"Four",5:"Five",6:"All six"}.get(n,str(n))
    verb="is" if n==1 else "are"
    t,e=CLASS_SEASON
    series=("the season series tied" if t==e else
            ("&rsquo;12 leading the season series" if t>e else "&rsquo;11 leading the season series"))
    score=f"{max(t,e)}&ndash;{min(t,e)}" if t!=e else f"{t}&ndash;{e}"
    return f"{w} of the six {verb} cross-class, with {series} {score}"

def _alltime_caption():
    e,t=CLASS_ALLTIME[1],CLASS_ALLTIME[0]      # (12, 11) -> e is '11, t is '12
    g=e-t
    if g==0: return "Level on every game ever played."
    lead="&rsquo;11" if g>0 else "&rsquo;12"
    return f"{lead} ahead by {'a single game' if abs(g)==1 else _gapword(g)+' games'}."
def _week_caption():
    t,e=CLASS_WK
    who="&rsquo;11 won the week" if e>t else ("&rsquo;12 won the week" if t>e else "The week split evenly")
    hi,lo=("&rsquo;12","&rsquo;11") if CLASS_PPG[0]>=CLASS_PPG[1] else ("&rsquo;11","&rsquo;12")
    a,b=(CLASS_PPG[0],CLASS_PPG[1]) if CLASS_PPG[0]>=CLASS_PPG[1] else (CLASS_PPG[1],CLASS_PPG[0])
    return f"{who}; {hi} outscored {lo} {a:.2f} to {b:.2f} per team."
def _season_caption():
    t,e=CLASS_SEASON
    if t==e: return "Dead level. Nothing between them."
    lead,g="&rsquo;12" if t>e else "&rsquo;11", abs(t-e)
    return f"{lead} lead the season by {'a single game' if g==1 else _gapword(g)+' games'}."


# ---------------------------------------------------------------------------
# SCHEDULE GUARD. The week-5 page shipped four invented matchups because they
# were typed from memory instead of fetched. Never type a future matchup again:
# this pulls the real schedule and aborts the build if NEXTWEEK disagrees.
# ---------------------------------------------------------------------------
import json, urllib.request
_LEAGUE = "1389693216323817472"
def _fetch_pairs(week):
    by = {}
    for m in json.load(urllib.request.urlopen(
            f"https://api.sleeper.app/v1/league/{_LEAGUE}/matchups/{week}")):
        by.setdefault(m["matchup_id"], []).append(m["roster_id"])
    rid = {v: k for k, v in ROSTER.items()}
    return {frozenset((ROSTER[a], ROSTER[b])) for a, b in by.values()}, by
ROSTER = {1:"Table Smashers",2:"maxhagler",3:"The Skin",4:"vaught12",5:"Kids College Funds",
          6:"Cooking With Friends",7:"scert",8:"Roughnecks",9:"YoSoyFiesta",10:"Uncle Rico",
          11:"Win One for the Lipper",12:"Team bxkeegan"}
_real, _raw = _fetch_pairs(WEEK + 1)
for _a, _b, _r, _t in NEXTWEEK:
    assert frozenset((_a, _b)) in _real, (
        f"NEXTWEEK is wrong: {_a} v {_b} is not in the week {WEEK+1} schedule. "
        f"Real pairings: {sorted(tuple(sorted(p)) for p in _real)}")
NEXTWEEK_CROSS = sum(1 for p in _real
                     for a, b in [tuple(p)] if CLASSOF.get(a) != CLASSOF.get(b))
print(f"  schedule guard: all {len(NEXTWEEK)} previewed matchups verified against "
      f"week {WEEK+1}; {NEXTWEEK_CROSS} of {len(_real)} are cross-class")

def cls(t): return CLASSOF.get(t,"x")   # "x" = neutral, for stories about more than one team
game_rows="".join(
 f'''<li class="g{' cross' if x else ''}">
   <span class="gt w c{cls(a)}">{a}</span><span class="gp w">{ap:.2f}</span>
   <span class="gd">def</span>
   <span class="gt l c{cls(b)}">{b}</span><span class="gp l">{bp:.2f}</span>
   <span class="gm">+{ap-bp:.2f}</span></li>''' for a,ap,b,bp,x in GAMES)
stand_rows="".join(
 f'<tr><td class="c{cls(t)}">{t}</td><td><b>{w}&ndash;{l}</b></td><td>{pf:.2f}</td>'
 f'<td class="dim">{pa:.2f}</td><td class="opt">{o:.2f}</td></tr>'
 for t,w,l,pf,pa,o in STAND)
eff_rows="".join(
 f'''<li><span class="en">{t}</span><span class="ebar"><span class="efill c{cls(t)}" style="width:{e}%"></span></span>
 <span class="ev">{e:.1f}%</span><span class="el">&minus;{lost:.1f}</span></li>''' for t,e,lost in EFF)
top_rows="".join(f'<li><span class="pv good">{p:.2f}</span><span class="pn">{n} <span class="pp">{ps}</span></span><span class="pt">{t}</span></li>' for p,n,ps,t in TOP)
dud_rows="".join(f'<li><span class="pv bad">{p:.2f}</span><span class="pn">{n} <span class="pp">{ps}</span></span><span class="pt">{t}</span></li>' for p,n,ps,t in DUDS)
callout_html=(f'<aside class="callout"><div class="coh"><span class="coi">{CALLOUT[0]}</span>'
 f'<span class="cot">{CALLOUT[1]}</span><span class="cok">{CALLOUT[2]}</span></div>'
 f'<p>{CALLOUT[3]}</p></aside>') if CALLOUT else ""
# The sellout watch. Optional: set SELLOUT = None in a week with nothing to add.
sellout_html=(f'<aside class="callout sellout"><div class="coh"><span class="coi">{SELLOUT[0]}</span>'
 f'<span class="cot">{SELLOUT[1]}</span><span class="cok">{SELLOUT[2]}</span></div>'
 f'{SELLOUT[3]}</aside>') if SELLOUT else ""
# The playoff picture. One-off; set PLAYOFFS = None to drop it.
playoffs_html = ""
if PLAYOFFS:
    _h, _intro, _rows, _outro = PLAYOFFS
    _label = {"in": "In", "bubble": "Bubble", "out": "Out"}
    _tr = "".join(
        f'<tr class="pf-{st}"><td class="pf-s"><span class="pf-chip pf-{st}">{_label[st]}</span></td>'
        f'<td class="pf-t c{cls(tm)}">{tm}</td><td class="pf-r">{rec}</td>'
        f'<td class="pf-p">{pf:.2f}</td><td class="pf-n">{path}</td></tr>'
        for st, tm, rec, pf, path in _rows)
    playoffs_html = (
        f'  <h2 class="disp">{_h}</h2>\n  {_intro}\n'
        '  <div class="tablewrap stack"><table class="pf">\n'
        '    <thead><tr><th scope="col">Status</th><th scope="col">Team</th>'
        '<th scope="col">W&ndash;L</th><th scope="col">Points for</th>'
        '<th scope="col">What it needs</th></tr></thead>\n'
        f'    <tbody>{_tr}</tbody>\n  </table></div>\n  {_outro}\n')

nextweek_html="".join(
 f'<div class="nw"><div class="nwh"><span class="nwt c{cls(a)}">{a}</span>'
 f'<span class="nwv">v</span><span class="nwt c{cls(b)}">{b}</span>'
 f'<span class="nwr">{r}</span></div><p>{t}</p></div>' for a,b,r,t in NEXTWEEK)

# The rest of the slate. NEXTWEEK only carries four write-ups, which meant two
# real fixtures vanished from the page every week -- Sam spotted his own missing
# from week 10. These are derived from _real, the schedule the guard fetched, so
# they are always complete and always correct.
_REC = {t: f"{w}&ndash;{l}" for t, w, l, *_ in STAND}
_shown = {frozenset((a, b)) for a, b, _, _ in NEXTWEEK}
_rest = sorted(tuple(sorted(p)) for p in _real if p not in _shown)
if _rest:
    nextweek_html += '<p class="nwrest-h">Also on the slate</p>' + "".join(
        f'<div class="nw rest"><div class="nwh">'
        f'<span class="nwt c{cls(a)}">{a}</span><span class="nwv">v</span>'
        f'<span class="nwt c{cls(b)}">{b}</span>'
        f'<span class="nwr">{_REC.get(a,"?")} vs {_REC.get(b,"?")}</span>'
        f'{"<span class=\'nwx\'>cross-class</span>" if cls(a) != cls(b) else ""}'
        f'</div></div>' for a, b in _rest)
    print(f"  also on the slate: {len(_rest)} further fixture(s) rendered")
# The trade ledger. TRADES comes straight from pull.py: for each side, the
# players received and what they have scored from the trade's week onward.
# The side with more points since is flagged; picks are listed, never priced.
def _tradeside(who, got, pts, picks, win):
    return (f'<tr class="{"tw" if win else "tl"}">'
            f'<td class="tm">{who}</td>'
            f'<td class="tg">{got or "&mdash;"}</td>'
            f'<td class="tp">{pts:.2f}</td>'
            f'<td class="tk">{picks or "&mdash;"}</td></tr>')
trades_html = ""
if TRADES:
    rows = []
    for wk, a, ag, ap, ak, b, bg, bp, bk in TRADES:
        rows.append(f'<tr class="twk"><td colspan="4">Week {wk}</td></tr>')
        rows.append(_tradeside(a, ag, ap, ak, ap > bp))
        rows.append(_tradeside(b, bg, bp, bk, bp > ap))
    trades_html = (
        '  <h2 class="disp">The trade ledger</h2>\n'
        '  <p class="sub-h">Every completed trade this season, and what each side has actually '
        'scored since the week it went through. Picks are listed, not priced &mdash; '
        'though two of them are going to hurt.</p>\n'
        '  <div class="tablewrap stack"><table class="trades">\n'
        '    <thead><tr><th scope="col">Manager</th><th scope="col">Received</th>'
        '<th scope="col">Pts since</th><th scope="col">Picks in</th></tr></thead>\n'
        '    <tbody>' + "".join(rows) + '</tbody>\n  </table></div>\n'
    )

story_html="".join(
 f'<section class="story"><div class="sh"><span class="si">{i}</span><span class="sk">{k}</span>'
 f'<span class="st c{cls(t)}">{t}</span></div><p>{b}</p></section>' for i,k,t,b in STORIES)

HTML=f'''<!doctype html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Week {WEEK} &mdash; EX Champions League</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@500;700;800&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,400&family=IBM+Plex+Mono:wght@400;500;600&display=swap">
<style>
:root{{
  --surface:#131519; --surface-2:#1B1E24;
  --ink:#EDEFF3; --ink-2:#A8AEBA; --ink-3:#757C89;
  --rule:#2A2E36; --rule-strong:#3A3F49;
  --c11:#4884CE; --c12:#C08A1E;
  --c11-wash:#1A2533; --c12-wash:#2A2313;
  --good:#4884CE; --bad:#C08A1E;
}}
*{{box-sizing:border-box}}
body{{background:var(--surface); color:var(--ink);
  font-family:"Newsreader",Georgia,serif; font-size:17px; line-height:1.55; margin:0;
  padding-block:44px 64px; padding-left:20px; padding-right:20px; -webkit-font-smoothing:antialiased}}
.wrap{{max-width:880px; margin:0 auto}}
.disp{{font-family:"Big Shoulders Display","Arial Narrow",sans-serif; font-weight:800; line-height:.92}}
.eyebrow,.gp,.gd,.gm,.gt,.sk,.ev,.el,.en,.pv,.pt,.pp,table,.cap,footer,.back
  {{font-family:"IBM Plex Mono",ui-monospace,Consolas,monospace}}
a.back{{display:inline-block; font-size:11px; letter-spacing:.12em; text-transform:uppercase;
  color:var(--ink-3); text-decoration:none; margin-bottom:22px; border-bottom:1px solid var(--rule); padding-bottom:3px}}
a.back:hover{{color:var(--ink-2)}}
.eyebrow{{font-size:11px; letter-spacing:.16em; text-transform:uppercase; color:var(--ink-3); margin:0 0 12px}}
h1.disp{{font-size:clamp(56px,13vw,104px); margin:0}}
.sub{{font-size:18px; color:var(--ink-2); margin:16px 0 0; max-width:56ch;
  border-left:2px solid var(--rule-strong); padding-left:16px}}
h2.disp{{font-size:26px; margin:46px 0 12px; letter-spacing:.02em}}
.games{{list-style:none; margin:0; padding:0}}
li.g{{display:grid; grid-template-columns:1fr auto 34px 1fr auto 62px; gap:10px; align-items:baseline;
  padding:12px 0; border-bottom:1px solid var(--rule)}}
li.g.cross{{background:linear-gradient(90deg,transparent,rgba(72,132,206,.05))}}
.gt{{font-size:14px; font-weight:600; white-space:nowrap; overflow:hidden; text-overflow:ellipsis}}
.gt.l{{color:var(--ink-3)!important; font-weight:400}}
.gp{{font-size:15px; font-weight:600; font-variant-numeric:tabular-nums}}
.gp.l{{color:var(--ink-3); font-weight:400}}
.gd{{font-size:10px; letter-spacing:.1em; text-transform:uppercase; color:var(--ink-3); text-align:center}}
.gm{{font-size:12px; color:var(--ink-3); text-align:right; font-variant-numeric:tabular-nums}}
.c11{{color:var(--c11)}} .c12{{color:var(--c12)}} .cx{{color:var(--ink)}}
.story{{border-left:3px solid var(--rule-strong); padding:2px 0 2px 18px; margin:0 0 26px}}
.story:nth-child(1){{border-left-color:var(--c11)}}
.story:nth-child(2){{border-left-color:var(--c12)}}
.story:nth-child(3){{border-left-color:var(--c11)}}
.story:nth-child(4){{border-left-color:var(--c12)}}
.sh{{display:flex; align-items:baseline; gap:10px; flex-wrap:wrap; margin-bottom:7px}}
.si{{font-size:17px}}
.sk{{font-size:10px; font-weight:600; letter-spacing:.13em; text-transform:uppercase; color:var(--ink-3)}}
.st{{font-size:15px; font-weight:600}}
.story p{{margin:0; font-size:16px; color:var(--ink-2); max-width:62ch}}
.cols{{display:grid; grid-template-columns:1fr 1fr; gap:18px 34px}}
.eff{{list-style:none; margin:0; padding:0}}
.eff li{{display:grid; grid-template-columns:132px 1fr 50px 48px; gap:10px; align-items:center;
  padding:6px 0; border-bottom:1px solid var(--rule)}}
.en{{font-size:12px; white-space:nowrap; overflow:hidden; text-overflow:ellipsis}}
.ebar{{height:8px; background:var(--surface-2); border-radius:2px; overflow:hidden}}
.efill{{display:block; height:100%}}
.efill.c11{{background:var(--c11)}} .efill.c12{{background:var(--c12)}}
.ev{{font-size:12px; font-weight:600; text-align:right; font-variant-numeric:tabular-nums}}
.el{{font-size:11px; color:var(--ink-3); text-align:right; font-variant-numeric:tabular-nums}}
.plist{{list-style:none; margin:0; padding:0}}
.plist li{{display:grid; grid-template-columns:62px 1fr; gap:10px; align-items:baseline;
  padding:7px 0; border-bottom:1px solid var(--rule)}}
.pv{{font-size:14px; font-weight:600; font-variant-numeric:tabular-nums}}
.pv.good{{color:var(--good)}} .pv.bad{{color:var(--bad)}}
.pn{{font-size:15.5px}}
.pp{{font-size:10px; color:var(--ink-3); letter-spacing:.06em}}
.pt{{grid-column:2; font-size:10.5px; color:var(--ink-3); letter-spacing:.05em; text-transform:uppercase}}
td.opt{{color:var(--ink-3); font-style:italic}}
.cap{{font-size:10.5px; letter-spacing:.12em; text-transform:uppercase; color:var(--ink-3); margin:0 0 8px}}
table{{border-collapse:collapse; width:100%; font-size:13px}}
th,td{{text-align:left; padding:7px 12px; border-top:1px solid var(--rule); white-space:nowrap; font-variant-numeric:tabular-nums}}
th{{font-size:10px; letter-spacing:.07em; text-transform:uppercase; color:var(--ink-3); background:var(--surface-2); font-weight:600}}
.tablewrap{{border:1px solid var(--rule); border-radius:3px; overflow-x:auto}}
.war{{display:grid; grid-template-columns:repeat(3,1fr); gap:12px; margin-top:12px}}
.warbox{{background:var(--surface-2); border:1px solid var(--rule); border-radius:3px; padding:14px 16px}}
.wark{{font-family:"IBM Plex Mono",monospace; font-size:9.5px; font-weight:600; letter-spacing:.12em;
  text-transform:uppercase; color:var(--ink-3)}}
.warv{{font-family:"Big Shoulders Display","Arial Narrow",sans-serif; font-weight:800;
  font-size:38px; line-height:.9; margin-top:7px; font-variant-numeric:tabular-nums}}
.warn2{{font-size:13px; color:var(--ink-2); margin-top:7px}}
.dash{{color:var(--ink-3); font-weight:500; font-size:.75em}}
.callout{{background:var(--surface-2); border:1px solid var(--rule-strong);
  border-left:4px solid var(--c11); border-radius:4px; padding:18px 22px; margin:6px 0 30px}}
.coh{{display:flex; align-items:baseline; gap:10px; flex-wrap:wrap; margin-bottom:8px}}
.coi{{font-size:18px}}
.cot{{font-family:"Big Shoulders Display","Arial Narrow",sans-serif; font-weight:800; font-size:23px; letter-spacing:.01em}}
.cok{{font-family:"IBM Plex Mono",monospace; font-size:9.5px; font-weight:600; letter-spacing:.14em;
  text-transform:uppercase; color:var(--ink-3)}}
.callout.sellout{{border-left-color:var(--c12)}}
.callout.sellout .cot{{color:var(--c12)}}
.sledger{{display:grid; grid-template-columns:1fr auto; gap:3px 14px; margin:12px 0 10px;
  font-family:"IBM Plex Mono",monospace; font-size:12.5px}}
.sledger .sl{{color:var(--ink-3)}}
.sledger .sv{{text-align:right; font-variant-numeric:tabular-nums; color:var(--ink-2)}}
.sledger .net{{border-top:1px solid var(--rule-strong); padding-top:5px; margin-top:3px; font-weight:600}}
.sledger .net.sv{{color:var(--c12)}}
.callout p{{margin:0; font-size:16px; color:var(--ink-2); max-width:64ch}}
.nw{{border-left:3px solid var(--rule-strong); padding:2px 0 2px 18px; margin:0 0 20px}}
.nw:nth-of-type(odd){{border-left-color:var(--c11)}}
.nw:nth-of-type(even){{border-left-color:var(--c12)}}
.nwh{{display:flex; align-items:baseline; gap:9px; flex-wrap:wrap; margin-bottom:6px}}
.nwt{{font-size:15px; font-weight:600}}
.nwv{{font-family:"IBM Plex Mono",monospace; font-size:10px; letter-spacing:.1em; text-transform:uppercase; color:var(--ink-3)}}
.nwr{{font-family:"IBM Plex Mono",monospace; font-size:10.5px; letter-spacing:.05em; color:var(--ink-3)}}
.nw p{{margin:0; font-size:16px; color:var(--ink-2); max-width:62ch}}
table.pf td.pf-t{{font-weight:600; white-space:nowrap}}
table.pf td.pf-r,table.pf td.pf-p{{font-family:"IBM Plex Mono",monospace; font-variant-numeric:tabular-nums; white-space:nowrap}}
table.pf td.pf-p{{text-align:right; color:var(--ink-3)}}
table.pf td.pf-n{{color:var(--ink-2); font-size:13.5px}}
table.pf td.pf-s{{width:1%}}
.pf-chip{{display:inline-block; font-family:"IBM Plex Mono",monospace; font-size:9px; font-weight:600;
  letter-spacing:.12em; text-transform:uppercase; padding:3px 7px; border-radius:2px; white-space:nowrap}}
.pf-chip.pf-in{{background:#1d3324; color:#6fd48b}}
.pf-chip.pf-bubble{{background:#3a2f16; color:var(--c12)}}
.pf-chip.pf-out{{background:#2a2126; color:#9a7079}}
tr.pf-out td{{opacity:.6}}
.pf-note{{font-size:14.5px; color:var(--ink-2); max-width:64ch; margin:14px 0 0;
  border-left:2px solid var(--rule-strong); padding-left:14px}}
table.trades td.tm{{font-weight:600; white-space:nowrap}}
table.trades td.tg{{color:var(--ink-2); font-size:13px}}
table.trades td.tp{{font-family:"IBM Plex Mono",monospace; font-variant-numeric:tabular-nums; text-align:right}}
table.trades td.tk{{font-family:"IBM Plex Mono",monospace; font-size:10px; color:var(--ink-3); white-space:nowrap}}
table.trades tr.twk td{{font-family:"IBM Plex Mono",monospace; font-size:9.5px; letter-spacing:.14em;
  text-transform:uppercase; color:var(--ink-3); padding-top:14px; border-bottom:none}}
table.trades tr.tw td.tp{{color:var(--c11); font-weight:600}}
table.trades tr.tl td.tp{{color:var(--ink-3)}}
.nwrest-h{{font-family:"IBM Plex Mono",monospace; font-size:9.5px; font-weight:600;
  letter-spacing:.14em; text-transform:uppercase; color:var(--ink-3); margin:26px 0 12px}}
.nw.rest{{margin-bottom:10px; padding-top:0; padding-bottom:0}}
.nw.rest .nwh{{margin-bottom:0}}
.nwx{{font-family:"IBM Plex Mono",monospace; font-size:9px; letter-spacing:.1em;
  text-transform:uppercase; color:var(--c12)}}
footer{{margin-top:48px; padding-top:16px; border-top:1px solid var(--rule);
  font-family:"IBM Plex Mono",monospace; font-size:10.5px; letter-spacing:.05em; color:var(--ink-3); line-height:1.8}}
@media (max-width:660px){{
  .cols{{grid-template-columns:1fr}}
  .war{{grid-template-columns:1fr}}
  li.g{{grid-template-columns:1fr auto; row-gap:2px}}
  li.g .gd{{display:none}} li.g .gm{{grid-column:2; text-align:right}}
  .eff li{{grid-template-columns:104px 1fr 46px 42px}}
  table{{font-size:11px}}
  th,td{{padding:6px 7px}}
  th{{font-size:9px; letter-spacing:.04em}}
  td:first-child{{max-width:118px; overflow:hidden; text-overflow:ellipsis}}

  /* The standings table stays a table - stacking twelve rows would be worse -
     but it overflowed by 59px, hiding the Optimal column. Tighten it to fit. */
  .tablewrap:not(.stack) th,.tablewrap:not(.stack) td{{padding:6px 6px; font-size:10.5px}}
  .tablewrap:not(.stack) td:first-child{{max-width:94px}}
  /* The real constraint is the header text: th is nowrap, so 'Points against'
     sets a floor on that column. Let the headers wrap to two lines instead. */
  .tablewrap:not(.stack) th{{white-space:normal; line-height:1.15; vertical-align:bottom}}

  /* Wide tables become one card per row. Without this the columns that carry
     the meaning scroll off the right edge of a phone and are never seen. */
  .tablewrap.stack{{border:none; border-radius:0; overflow-x:visible}}
  .tablewrap.stack thead{{display:none}}
  .tablewrap.stack table,.tablewrap.stack tbody,.tablewrap.stack tr,.tablewrap.stack td{{
    display:block; width:auto}}
  .tablewrap.stack table{{font-size:13px}}
  .tablewrap.stack tr{{background:var(--surface-2); border:1px solid var(--rule);
    border-radius:3px; padding:13px 15px; margin:0 0 9px}}
  .tablewrap.stack td{{border:none; padding:0; white-space:normal;
    max-width:none; overflow:visible; text-overflow:clip}}

  table.pf td.pf-s{{margin-bottom:8px}}
  table.pf td.pf-t{{font-size:16.5px; margin-bottom:4px}}
  table.pf td.pf-r,table.pf td.pf-p{{display:inline; font-size:12px; color:var(--ink-3)}}
  table.pf td.pf-r::after{{content:" · "}}
  table.pf td.pf-p::after{{content:" pts for"}}
  table.pf td.pf-n{{margin-top:9px; font-size:14px; color:var(--ink-2)}}
  tr.pf-out td{{opacity:1}}
  tr.pf-out{{opacity:.62}}

  table.trades tr.twk{{background:none; border:none; border-radius:0;
    padding:0; margin:16px 0 7px}}
  table.trades tr.twk td{{font-size:9.5px; padding:0}}
  table.trades td.tm{{font-size:15.5px; margin-bottom:5px}}
  table.trades td.tg{{margin-bottom:6px; font-size:13px}}
  table.trades td.tp{{text-align:left; font-size:13px}}
  table.trades td.tp::before{{content:"Points since: "; color:var(--ink-3)}}
  table.trades td.tk{{margin-top:3px}}
  table.trades td.tk::before{{content:"Picks in: "}}
}}
</style>
</head>
<body>
<div class="wrap">
  <a class="back" href="index.html">&larr; EX Champions League</a>
  <p class="eyebrow">{SEASON} Season &nbsp;&middot;&nbsp; Recap</p>
  <h1 class="disp">Week {WEEK}</h1>
  <p class="sub">{SUB}</p>

{playoffs_html}
  <h2 class="disp">Scoreboard</h2>
  <ul class="games">{game_rows}</ul>

  <h2 class="disp">The week in four parts</h2>
  {story_html}
  {callout_html}
  {sellout_html}

  <h2 class="disp">Standings</h2>
  <p class="cap">Season to date &middot; Optimal is what every lineup would have scored if perfectly set</p>
  <div class="tablewrap"><table>
    <thead><tr><th scope="col">Team</th><th scope="col">Record</th><th scope="col">Points for</th><th scope="col">Points against</th><th scope="col">Optimal</th></tr></thead>
    <tbody>{stand_rows}</tbody>
  </table></div>

  <h2 class="disp">Who set their lineup</h2>
  <p class="cap">Share of the best lineup that roster could have started &middot; points left on the bench</p>
  <ul class="eff">{eff_rows}</ul>

  <h2 class="disp">Best and worst</h2>
  <div class="cols">
    <div><p class="cap">Top starts</p><ul class="plist">{top_rows}</ul></div>
    <div><p class="cap">Started anyway</p><ul class="plist">{dud_rows}</ul></div>
  </div>

  <h2 class="disp">The class war</h2>
  <div class="war">
    <div class="warbox"><div class="wark">This week</div>
      <div class="warv"><span class="c11">{CLASS_WK[1]}</span><span class="dash">&ndash;</span><span class="c12">{CLASS_WK[0]}</span></div>
      <p class="warn2">{_week_caption()}</p></div>
    <div class="warbox"><div class="wark">{SEASON} to date</div>
      <div class="warv"><span class="c12">{CLASS_SEASON[0]}</span><span class="dash">&ndash;</span><span class="c11">{CLASS_SEASON[1]}</span></div>
      <p class="warn2">{_season_caption()}</p></div>
    <div class="warbox"><div class="wark">All time</div>
      <div class="warv"><span class="c11">{CLASS_ALLTIME[1]}</span><span class="dash">&ndash;</span><span class="c12">{CLASS_ALLTIME[0]}</span></div>
      <p class="warn2">{_alltime_caption()}</p></div>
  </div>

{trades_html}
  <h2 class="disp">Next week</h2>
  <p class="cap">{_nextweek_caption()}</p>
  {nextweek_html}

  <footer>Source: Sleeper API, pulled {DATED}. Efficiency is points scored as a share of the highest-scoring legal lineup that roster could have started.</footer>
</div>
</body>
</html>
'''
publish(f"week-{WEEK}.html", HTML)
