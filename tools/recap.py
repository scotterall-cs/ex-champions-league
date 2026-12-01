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

WEEK = 12
SEASON = "2026"
DATED = "1 December 2026"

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
 ("maxhagler",189.12,"Roughnecks",97.86,True),
 ("Table Smashers",123.96,"scert",122.50,True),
 ("Kids College Funds",123.92,"Team bxkeegan",98.94,False),
 ("Uncle Rico",110.82,"The Skin",92.74,True),
 ("Cooking With Friends",110.74,"vaught12",104.60,False),
 ("YoSoyFiesta",87.94,"Win One for the Lipper",37.46,False),
]
CLASSOF={"Table Smashers":T,"maxhagler":T,"The Skin":T,"vaught12":T,"Cooking With Friends":T,
 "Kids College Funds":E,"scert":E,"Roughnecks":E,"YoSoyFiesta":E,"Uncle Rico":E,
 "Win One for the Lipper":E,"Team bxkeegan":E}
STAND=[("maxhagler",10,2,1520.84,1212.86,1773.44),
 ("Uncle Rico",9,3,1292.34,1113.14,1374.34),
 ("Kids College Funds",8,4,1307.72,1205.92,1539.14),
 ("YoSoyFiesta",6,6,1322.32,1234.64,1477.76),
 ("Table Smashers",6,6,1288.54,1212.58,1415.24),
 ("The Skin",6,6,1278.46,1267.10,1348.66),
 ("vaught12",6,6,1252.28,1184.18,1428.34),
 ("Team bxkeegan",6,6,1111.78,1152.06,1256.30),
 ("Cooking With Friends",5,7,1245.18,1256.92,1386.28),
 ("scert",4,8,1186.32,1344.78,1332.92),
 ("Win One for the Lipper",4,8,951.94,1159.16,1111.46),
 ("Roughnecks",2,10,999.86,1414.24,1147.16)]
EFF=[("Uncle Rico",100.0,0.00),
 ("scert",100.0,0.00),
 ("vaught12",92.0,9.10),
 ("The Skin",90.7,9.50),
 ("Roughnecks",89.6,11.30),
 ("Table Smashers",88.9,15.40),
 ("maxhagler",86.4,29.80),
 ("Cooking With Friends",86.2,17.80),
 ("Team bxkeegan",85.6,16.70),
 ("Win One for the Lipper",84.8,6.70),
 ("Kids College Funds",83.8,23.92),
 ("YoSoyFiesta",81.2,20.40)]
TOP=[(45.70,"Jahmyr Gibbs","RB","maxhagler"),
 (42.00,"Chuba Hubbard","RB","maxhagler"),
 (40.00,"Rhamondre Stevenson","RB","Table Smashers"),
 (37.50,"DeVonta Smith","WR","Roughnecks"),
 (31.80,"Javonte Williams","RB","vaught12")]
DUDS=[(-1.00,"Colston Loveland","TE","YoSoyFiesta"),
 (0.00,"Brock Bowers","TE","Table Smashers"),
 (0.00,"Buccaneers","DEF","Win One for the Lipper"),
 (0.00,"Chase McLaughlin","K","Roughnecks")]
TRADES=[(1,"Armstrong","",0.00,"2026 R9; 2026 R10","Dan","",0.00,"2026 R11; 2026 R8"),
 (8,"Max","Sam LaPorta (TE); George Pickens (WR); Vikings (DEF)",158.70,"2027 R11; 2027 R14","Joe","Keon Coleman (WR); TreVeyon Henderson (RB); Browns (DEF)",8.40,"2027 R4; 2027 R6"),
 (11,"Sam","Garrett Wilson (WR)",14.80,"","Greg","Mike Evans (WR)",24.80,"2027 R3"),
 (11,"Sam","Josh Allen (QB)",19.70,"","Greg","Brock Purdy (QB)",22.20,"2027 R2"),
 (12,"Scott","Rico Dowdle (RB)",5.90,"2027 R5","Greg","Kenneth Walker III (RB)",0.00,"2027 R9"),
 (12,"Tyler","Bhayshul Tuten (RB)",0.00,"2027 R2","Armstrong","Amon-Ra St. Brown (WR)",18.10,"2027 R4")]
STORIES = [
 ("&#128165;","189.12. The highest score this league has ever seen","maxhagler",
  "Max broke the all-time record and did not leave a scratch on it. <b>189.12</b> beats Tyler&rsquo;s 167.86 "
  "from 2025 by <b>21.26</b>. <b>Jahmyr Gibbs went for 45.70 and Chuba Hubbard for 42.00</b> &mdash; 87.70 "
  "from two running backs, which on its own would have beaten Tom&rsquo;s entire team. "
  "Joe was the unfortunate opposite number and lost by <b>91.26</b>, the fourth-biggest beating on record. "
  "Max is <b>10&ndash;2</b>."),
 ("&#128184;","Sam sold the future and bought a worse team","The Skin",
  "Two weeks ago Sam sent Greg <b>Mike Evans, Brock Purdy, a 2027 second-round pick and a 2027 third-round "
  "pick</b>, and got back Garrett Wilson and Josh Allen. Since that moment the players he gave away have "
  "scored <b>47.00</b> for Greg. The players he received have scored <b>34.50</b> for him. "
  "<b>He paid two premium picks to become 12.50 points worse.</b> "
  "He sold Purdy immediately after Purdy&rsquo;s two best weeks of the season &mdash; 57.94 across weeks nine "
  "and ten &mdash; and the punchline arrived on schedule: <b>Greg beat him 110.82 to 92.74 on Sunday</b>, "
  "with Mike Evans in the starting lineup. Greg is 9&ndash;3, Sam is 6&ndash;6, and Greg owns Sam&rsquo;s "
  "first two picks of next year. Full ledger below."),
 ("&#128557;","Scott was perfect and lost by a point and a half","scert",
  "Tyler beat him <b>123.96 to 122.50</b>. Scott set a <b>flawless lineup &mdash; 100.0% efficiency, 0.00 on "
  "the bench</b>, scored 122.50, his third-best of the season, and lost by <b>1.46</b>. "
  "Last week he left a winning lineup on his bench; this week he left nothing at all and it made no "
  "difference. He is 4&ndash;8 with 1186.32 points scored and <b>1344.78</b> conceded. "
  "At some point this stops being a run of luck and starts being a haunting."),
 ("&#127891;","Level again, with five cross-class games to come","The class war",
  "Tom posted <b>37.46</b>, the <b>second-lowest score in the league&rsquo;s recorded history</b>, and Dan "
  "beat him without getting out of second gear. &rsquo;12 took the week 2&ndash;1 and the all-time series is "
  "<b>63&ndash;63</b> &mdash; level for the second time in three weeks. "
  "<b>Five of next week&rsquo;s six games are cross-class.</b> Whatever happens to this rivalry happens on Sunday."),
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
 "Joe scored <b>97.86</b>, his best in six weeks, got <b>37.50 out of DeVonta Smith</b> &mdash; the "
 "fourth-highest score anyone posted all week &mdash; set 89.6% of his optimal lineup, and lost by 91.26. "
 "Because the man opposite him put up <b>the highest score in the history of this league</b>. "
 "There is no lesson here and nothing he could have done. You can play your best football in six weeks and "
 "still be the answer to a trivia question. "
 "He is 2&ndash;10 and has now had <b>1414.24</b> points thrown at him, nearly seventy more than anyone else has "
 "faced. The corner has run out of ways to say this is unfair, so it will simply say it again: this is unfair.")
NEXTWEEK = [
 ("maxhagler","Kids College Funds","Max 10&ndash;2 vs Armstrong 8&ndash;4",
  "First against third, cross-class, a week after Max scored 189.12. Armstrong has just added Amon-Ra "
  "St. Brown, who has scored 18.10 since. Max has a season optimal of <b>1773.44</b>, two hundred and "
  "thirty-four clear of the field. Somebody has to slow him down and nobody has."),
 ("Cooking With Friends","Uncle Rico","Detrick 5&ndash;7 vs Greg 9&ndash;3",
  "Greg ran a <b>perfect lineup</b> last week while beating Sam with Sam&rsquo;s own wide receiver. "
  "He is 9&ndash;3 and now holds Sam&rsquo;s first two picks of 2027 and a ninth from Scott. Detrick is 5&ndash;7 and has quietly "
  "won two of three. Cross-class, with the series level at 63&ndash;63."),
 ("The Skin","Win One for the Lipper","Sam 6&ndash;6 vs Tom 4&ndash;8",
  "Sam is 6&ndash;6 and out of picks to sell. Tom has just posted 37.46, the second-lowest score ever "
  "recorded in this league, and somehow still has four wins. Cross-class, and on current form genuinely "
  "difficult to call, which says more about Sam than about Tom."),
 ("Table Smashers","Team bxkeegan","Tyler 6&ndash;6 vs Brian 6&ndash;6",
  "Identical records, opposite styles. Tyler just won by 1.46 against a perfect lineup; Brian has the fewest "
  "points of any team on .500 at 1111.78 and keeps hanging around. Cross-class, and one of them leaves "
  "the week with a losing record."),
]
CLASS_WK=(2,1); CLASS_PPG=(124.23,97.06); CLASS_SEASON=(22,16); CLASS_ALLTIME=(63,63)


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
        '  <div class="tablewrap"><table class="trades">\n'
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
.callout p{{margin:0; font-size:16px; color:var(--ink-2); max-width:64ch}}
.nw{{border-left:3px solid var(--rule-strong); padding:2px 0 2px 18px; margin:0 0 20px}}
.nw:nth-of-type(odd){{border-left-color:var(--c11)}}
.nw:nth-of-type(even){{border-left-color:var(--c12)}}
.nwh{{display:flex; align-items:baseline; gap:9px; flex-wrap:wrap; margin-bottom:6px}}
.nwt{{font-size:15px; font-weight:600}}
.nwv{{font-family:"IBM Plex Mono",monospace; font-size:10px; letter-spacing:.1em; text-transform:uppercase; color:var(--ink-3)}}
.nwr{{font-family:"IBM Plex Mono",monospace; font-size:10.5px; letter-spacing:.05em; color:var(--ink-3)}}
.nw p{{margin:0; font-size:16px; color:var(--ink-2); max-width:62ch}}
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
}}
</style>
</head>
<body>
<div class="wrap">
  <a class="back" href="index.html">&larr; EX Champions League</a>
  <p class="eyebrow">{SEASON} Season &nbsp;&middot;&nbsp; Recap</p>
  <h1 class="disp">Week {WEEK}</h1>
  <p class="sub">{SUB}</p>

  <h2 class="disp">Scoreboard</h2>
  <ul class="games">{game_rows}</ul>

  <h2 class="disp">The week in four parts</h2>
  {story_html}
  {callout_html}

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
