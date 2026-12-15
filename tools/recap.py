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

WEEK = 14
SEASON = "2026"
DATED = "15 December 2026"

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
 ("The Skin",139.84,"scert",118.98,True),
 ("maxhagler",136.54,"Table Smashers",111.54,False),
 ("Kids College Funds",133.26,"Roughnecks",74.78,False),
 ("YoSoyFiesta",111.34,"Team bxkeegan",76.88,False),
 ("Uncle Rico",105.48,"vaught12",87.36,True),
 ("Win One for the Lipper",105.42,"Cooking With Friends",94.84,True),
]
CLASSOF={"Table Smashers":T,"maxhagler":T,"The Skin":T,"vaught12":T,"Cooking With Friends":T,
 "Kids College Funds":E,"scert":E,"Roughnecks":E,"YoSoyFiesta":E,"Uncle Rico":E,
 "Win One for the Lipper":E,"Team bxkeegan":E}
STAND=[("maxhagler",11,3,1767.54,1435.22,2054.62),
 ("Uncle Rico",11,3,1517.44,1312.08,1615.24),
 ("Kids College Funds",10,4,1551.80,1390.86,1813.88),
 ("YoSoyFiesta",8,6,1572.88,1407.38,1741.72),
 ("The Skin",7,7,1501.68,1478.08,1577.88),
 ("vaught12",7,7,1423.94,1360.06,1609.84),
 ("Team bxkeegan",7,7,1287.00,1335.48,1437.02),
 ("Table Smashers",6,8,1472.16,1447.46,1649.18),
 ("Win One for the Lipper",6,8,1149.36,1337.38,1325.38),
 ("Cooking With Friends",5,9,1451.60,1481.96,1612.90),
 ("scert",4,10,1401.16,1623.84,1557.20),
 ("Roughnecks",2,12,1145.04,1631.80,1346.84)]
EFF=[("vaught12",100.0,0.00),
 ("The Skin",97.6,3.40),
 ("Team bxkeegan",96.7,2.60),
 ("YoSoyFiesta",95.9,4.70),
 ("scert",93.7,7.98),
 ("Cooking With Friends",92.9,7.30),
 ("Win One for the Lipper",91.9,9.30),
 ("maxhagler",90.4,14.44),
 ("Uncle Rico",88.7,13.50),
 ("Kids College Funds",85.2,23.12),
 ("Table Smashers",76.8,33.72),
 ("Roughnecks",62.4,45.00)]
TOP=[(38.60,"Jaxon Smith-Njigba","WR","Table Smashers"),
 (38.50,"Chuba Hubbard","RB","maxhagler"),
 (36.14,"Josh Allen","QB","The Skin"),
 (28.50,"Jameson Williams","WR","scert"),
 (28.18,"Bryce Young","QB","Roughnecks")]
DUDS=[(-4.00,"Bills","DEF","Roughnecks"),
 (0.00,"Chris Godwin Jr.","WR","Win One for the Lipper"),
 (0.00,"DeVonta Smith","WR","Roughnecks"),
 (0.40,"Emmett Johnson","RB","Table Smashers")]
TRADES=[(1,"Armstrong","",0.00,"2026 R9; 2026 R10","Dan","",0.00,"2026 R11; 2026 R8"),
 (8,"Max","Sam LaPorta (TE); George Pickens (WR); Vikings (DEF)",185.60,"2027 R11; 2027 R14","Joe","Keon Coleman (WR); TreVeyon Henderson (RB); Browns (DEF)",15.40,"2027 R4; 2027 R6"),
 (11,"Sam","Garrett Wilson (WR)",21.90,"","Greg","Mike Evans (WR)",34.50,"2027 R3"),
 (11,"Sam","Josh Allen (QB)",78.52,"","Greg","Brock Purdy (QB)",71.00,"2027 R2"),
 (12,"Sam","",0.00,"2027 R14; 2027 R15","Greg","",0.00,""),
 (12,"Scott","Rico Dowdle (RB)",8.70,"2027 R5","Greg","Kenneth Walker III (RB)",26.50,"2027 R9"),
 (12,"Tyler","Bhayshul Tuten (RB)",13.90,"2027 R2","Armstrong","Amon-Ra St. Brown (WR)",47.40,"2027 R4")]
STORIES = [
 ("&#128682;","Win and in, lose and out","YoSoyFiesta",
  "Dan against Brian was the only game on the slate where the winner made the playoffs and the loser "
  "did not. Both were 7&ndash;6. <b>Dan won it 111.34 to 76.88</b> and is the fourth seed; Brian finished "
  "7&ndash;7 and is watching. "
  "What makes it worse for everybody else is where Dan came from: <b>he was 4&ndash;6 after week ten</b> "
  "and has won four straight since. He ends the regular season with <b>1572.88 points, more than anyone "
  "in the league except Max</b>, and the only three championships still left in the bracket."),
 ("&#127942;","Max takes the top seed, and a record with it","maxhagler",
  "Max beat Tyler <b>136.54 to 111.54</b> to finish 11&ndash;3 and first. His <b>1767.54 points are the "
  "most any team has scored in a regular season since this league moved to Sleeper</b>, 70.50 clear of "
  "Greg&rsquo;s 1697.04 in 2025 and 194.66 clear of anyone this year. Over the last three weeks he has "
  "averaged 145.27. "
  "The one thing anyone can still hold against him: he has abandoned <b>287.08 points on his own bench</b> "
  "this season, the most in the league. He is winning this comfortably and playing it badly."),
 ("&#128564;","Taylor qualifies without doing anything","vaught12",
  "Taylor lost <b>87.36 to 105.48</b> to Greg and went through anyway, because Brian lost as well and "
  "Tyler could not catch him. He is the sixth seed on 7&ndash;7 with <b>1423.94 points, the fewest of the "
  "six who made it</b>, and his last three weeks average <b>92.09</b>, also the lowest of the six. "
  "He has lost three of his last five. He now plays Armstrong, who has won four in a row."),
 ("&#127891;","&rsquo;12 win the scoring and lose the week","The class war",
  "Three cross-class games and <b>&rsquo;12 took one of them</b> &mdash; Sam over Scott &mdash; while Greg "
  "beat Taylor and Tom beat Detrick. The annoying part for &rsquo;12 is that they <b>outscored &rsquo;11 "
  "114.02 to 103.73 per team</b> and still lost the day 2&ndash;1. "
  "&rsquo;12 keep the 2026 series <b>24&ndash;22</b>; &rsquo;11 extend the all-time lead to <b>69&ndash;65</b>, "
  "four games. And the bracket splits them <b>three apiece</b>, so the rivalry decides the title too."),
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
 "<p>Armstrong beat Joe <b>133.26 to 74.78</b>, and that is 2&ndash;12 and the end of the regular season. "
 "Three things are true about his Sunday and the corner is pleased to report that one of them is "
 "genuinely good: he started <b>Bryce Young for 28.18</b>, the fifth-best individual score anyone got all "
 "week. He also started the <b>Bills defence for minus four</b>, the worst start in the league. "
 "And he set 62.4% of his lineup, the lowest mark of the twelve, leaving 45.00 on the bench. "
 "His best available was 119.78, which would have beaten eight of the other eleven teams on the day and "
 "still lost to Armstrong, which is the season in one line.</p>"
 "<p>He finishes having had <b>1631.80</b> points thrown at him, more than anyone else in the league, and "
 "with 1145.04 scored. <b>Last season he scored 1642.52 and finished second.</b> Same manager, 497.48 "
 "fewer points, and a schedule that never once gave him a soft week.</p>"
 "<p>Which makes the last bit almost funny. The six who missed out play a consolation bracket from week "
 "15, and <b>Joe has a bye</b>. The fixtures have spent fourteen weeks doing this to him and have "
 "finished by giving him a week off. Take it, Joe.</p>")
SELLOUT = ("&#128184;","The sellout watch","Verdict pending",
 '<p>Three weeks ago Sam mortgaged 2027 to win now. On Sunday he made the playoffs. '
 'Both of those sentences are true and the second one is a great deal more fun than anything this '
 'section has had to report so far.</p>'
 '<div class="sledger">'
 '<span class="sl">Players Sam sent Greg have scored</span><span class="sv">105.50</span>'
 '<span class="sl">Players Sam got back have scored</span><span class="sv">100.42</span>'
 '<span class="sl net">The deal, so far</span><span class="sv net">&minus;5.08</span>'
 '</div>'
 '<p>It was <b>26.54 underwater last week</b>. Then <b>Josh Allen posted 36.14</b> &mdash; the third-best '
 'individual score in the league &mdash; in the one game Sam had to win, and the deal closed by <b>21.46 '
 'in seven days</b>. Sam scored <b>139.84, the highest score anyone managed in week 14</b>, beat Scott, '
 'and went from seventh to fifth. The trade did exactly what it was bought to do, in the only week it '
 'absolutely had to.</p>'
 '<p>Now the part that still stings. Sam finished <b>7&ndash;7</b>. And he has the <b>best lineup '
 'efficiency in the league this season &mdash; 95.17% of his optimal &mdash; and has left only 76.20 '
 'points on his bench all year, the fewest of the twelve by over twenty</b>. Nobody has managed a roster '
 'better and he finished level. That is not bad luck and it is not bad management. It is a roster that '
 'needed the trade, which is precisely why he made it.</p>'
 '<p>And here is the bill. Greg, who took the other side, finished <b>11&ndash;3 as the second seed</b> '
 'and is holding <b>Sam&rsquo;s 2027 second and third-round picks</b>. What Sam got back, pick-wise, was '
 'a fourteenth and a fifteenth. <b>Three games now stand between &ldquo;he sold out and it worked&rdquo; '
 'and &ldquo;he bought Greg a draft.&rdquo;</b> Round one is Dan, who has won four straight. Go on then.</p>')
PLAYOFFS = None
BRACKET = ("The bracket",
 '<p class="sub-h">Six of the twelve go through, seeded on record with points for breaking every tie. '
 'Week 14 settled all of it. <b>The top two seeds sit out round one</b>; the other four play in week 15 '
 'and the winners come back to meet Max and Greg. Three rounds, one game each, no second legs. '
 'Everything below is read straight from Sleeper&rsquo;s bracket &mdash; the seeds, the ties and which '
 'half of the draw each bye lands in &mdash; and not one line of it is typed here.</p>',
 [
  ("&#9312;","Round one &middot; week 15","YoSoyFiesta v The Skin",
   "<p>The four seed against the five, and <b>they have already met</b>: week nine, <b>Sam won it "
   "119.08 to 106.00</b>. Since then the two have travelled in opposite directions and arrived at the "
   "same place.</p>"
   "<p>Dan was <b>4&ndash;6 after week ten</b> and has won four straight to finish 8&ndash;6, with "
   "1572.88 points &mdash; second only to Max &mdash; and three championships behind him (2015, 2019, "
   "2024), the only three-time winner left in the draw. The other man with three, Tyler, did not qualify.</p>"
   "<p>Sam arrives the other way round: <b>7&ndash;7, five losses in his last eight</b>, and then 139.84 "
   "on the final Sunday, the highest score of the week. He has the best lineup efficiency in the league "
   "and the fewest bench points, and he traded his 2027 away to be standing here. Dan averages 112.83 "
   "over the last three weeks; Sam averages 105.32. Somebody&rsquo;s season ends on Sunday.</p>"),
  ("&#9313;","Round one &middot; week 15","Kids College Funds v vaught12",
   "<p>The three seed against the six, and another rematch: week four, <b>Armstrong won it 96.68 to "
   "91.18</b>, by five and a half points.</p>"
   "<p>They could not be in more different form. <b>Armstrong has won four in a row</b> to finish "
   "10&ndash;4 with 1551.80 points, third-most in the league, and he spent the last fortnight beating "
   "Max by 0.66 and then putting 133.26 on Joe. <b>Taylor has lost three of five</b>, averages 92.09 "
   "over his last three, and qualified on Sunday by losing.</p>"
   "<p>One number for Armstrong to think about, though: he has left <b>262.08 points on his bench</b> "
   "this season, second-most in the league, and his season efficiency of 85.6% is eleventh of twelve. "
   "He has been good enough to carry that. One week of it in a knockout and he is finished.</p>"),
  ("&#9314;","The bye &middot; top seed","maxhagler",
   "<p>11&ndash;3, <b>1767.54 points, and a week off</b>. He scored more in this regular season than any "
   "team has managed in the three years this league has been on Sleeper, and he beat the next-best team "
   "this year by 194.66. His last three weeks: 145.27 a game.</p>"
   "<p>And he has <b>never won this</b>. Six top-six finishes, a runner-up in 2022, no title. "
   "He is also the most wasteful manager in the league &mdash; <b>287.08 points left on his bench</b>, "
   "the worst figure of the twelve &mdash; which is the only crack anybody has to work with. "
   "He waits for Armstrong or Taylor.</p>"),
  ("&#9315;","The bye &middot; second seed","Uncle Rico",
   "<p>Also 11&ndash;3. Second on the tiebreak, <b>250.10 points behind Max</b>, which is the single "
   "widest tiebreak gap in the field and the reason he is not top seed.</p>"
   "<p>He is the <b>defending champion</b>, he started the season <b>8&ndash;0</b>, he then lost three "
   "straight, and he has won three straight since. He has conceded <b>1312.08</b>, the fewest in the "
   "league, and he has 93.95% season efficiency, second-best. "
   "He also has Sam&rsquo;s 2027 second and third-round picks in his back pocket, which he will enjoy "
   "whatever happens next. He waits for Dan or Sam.</p>"),
 ],
 '<p class="pf-note"><b>And the ones who missed.</b> Brian finished 7&ndash;7, the same record as Sam and '
 'Taylor, and goes out on points for: <b>1287.00, tenth of twelve</b>, 214.68 behind Sam. He had it in his '
 'own hands on Sunday and lost 76.88 to 111.34. Tyler misses at 6&ndash;8 having scored <b>1472.16</b>, '
 '48.22 more than the man who took the last seed. '
 'The six who missed out play a consolation bracket of their own from week 15, in which Joe and Scott have '
 'the byes &mdash; the first thing the schedule has given Joe all year.</p>')
NEXTWEEK = []        # no preview: the next round is the bracket above
CLASS_WK=(1,2); CLASS_PPG=(114.02,103.73); CLASS_SEASON=(24,22); CLASS_ALLTIME=(65,69)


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
# Once the regular season is over, the "schedule" Sleeper still serves for
# week N+1 is the unplayed regular-season slate, NOT the playoff bracket.
# Previewing it would publish six fixtures that will never happen. So in a week
# with no preview (NEXTWEEK empty) the guard stands down and the bracket
# feature covers the next round instead.
if NEXTWEEK:
    _real, _raw = _fetch_pairs(WEEK + 1)
    for _a, _b, _r, _t in NEXTWEEK:
        assert frozenset((_a, _b)) in _real, (
            f"NEXTWEEK is wrong: {_a} v {_b} is not in the week {WEEK+1} schedule. "
            f"Real pairings: {sorted(tuple(sorted(p)) for p in _real)}")
    NEXTWEEK_CROSS = sum(1 for p in _real
                         for a, b in [tuple(p)] if CLASSOF.get(a) != CLASSOF.get(b))
    print(f"  schedule guard: all {len(NEXTWEEK)} previewed matchups verified against "
          f"week {WEEK+1}; {NEXTWEEK_CROSS} of {len(_real)} are cross-class")
else:
    _real, NEXTWEEK_CROSS = set(), 0
    print(f"  schedule guard: stood down, no week {WEEK+1} preview on this page")

def cls(t): return CLASSOF.get(t,"x")   # "x" = neutral, for stories about more than one team

# ---------------------------------------------------------------------------
# THE BRACKET. Runs in the last regular-season week only; set BRACKET = None in
# every other week. The structure is FETCHED from Sleeper's winners_bracket
# endpoint and never typed. Seeds are derived from STAND, which is already
# ordered by record then points for. Four guards, because a wrong bracket is
# the one error nobody in the league would let go:
#   1. the six teams in the bracket are exactly the top six of STAND
#   2. the two teams on a bye are seeds 1 and 2
#   3. each round-one tie is a higher seed against a lower one
#   4. the semi-final feed -- which round-one tie each bye team inherits --
#      is read back off BOTH completed seasons rather than assumed. Sleeper
#      omits t1_from/t2_from on the semis while they are unplayed, so this is
#      the only honest way to know. If Sleeper ever changes the layout the
#      assertion fires and the build stops.
# ---------------------------------------------------------------------------
bracket_html = ""
if BRACKET:
    _bh, _bintro, _bties, _boutro = BRACKET
    _SEED = {r[0]: i for i, r in enumerate(STAND, 1)}
    _REC2 = {r[0]: f"{r[1]}&ndash;{r[2]}" for r in STAND}
    def _bget(lid):
        return {m["m"]: m for m in json.load(urllib.request.urlopen(
            f"https://api.sleeper.app/v1/league/{lid}/winners_bracket"))}
    _bm = _bget(_LEAGUE)
    _nm = lambda rid: ROSTER[rid] if rid else None

    _field = {_nm(m.get(k)) for m in _bm.values() for k in ("t1", "t2") if m.get(k)}
    _top6 = {r[0] for r in STAND[:6]}
    assert _field == _top6, f"bracket field {sorted(_field)} is not the top six {sorted(_top6)}"

    _r1 = {mid: m for mid, m in _bm.items() if m["r"] == 1 and not m.get("p")}
    _playing = {_nm(m[k]) for m in _r1.values() for k in ("t1", "t2")}
    _byes = sorted(_top6 - _playing, key=lambda t: _SEED[t])
    assert [_SEED[t] for t in _byes] == [1, 2], (
        "expected seeds 1 and 2 on a bye, got %s" % [(t, _SEED[t]) for t in _byes])
    for _mid, _m in _r1.items():
        _s1, _s2 = _SEED[_nm(_m["t1"])], _SEED[_nm(_m["t2"])]
        assert {_s1, _s2} <= {3, 4, 5, 6}, f"round one tie m{_mid} is not seeds 3-6"

    _FEED = {3: 2, 4: 1}        # semi m3 takes the winner of m2, m4 takes m1
    _PRIOR = ("1125051564969459721", "1250184185579048960")   # 2024, 2025
    for _lid in _PRIOR:
        _old = _bget(_lid)
        for _sm, _rm in _FEED.items():
            assert _old[_sm]["t2"] == _old[_rm]["w"], (
                f"league {_lid}: semi m{_sm} did not take the winner of m{_rm}; "
                "the bracket layout has changed and BRACKET must be re-derived")
    print(f"  bracket: field verified as the top six; byes to seeds 1 and 2; "
          f"semi-final feed confirmed against {len(_PRIOR)} completed seasons")

    def _slot(team, tbd=None):
        if team:
            return (f'<div class="bks"><span class="bksd">{_SEED[team]}</span>'
                    f'<span class="bkt c{cls(team)}">{team}</span>'
                    f'<span class="bkr">{_REC2[team]}</span></div>')
        return ('<div class="bks tbd"><span class="bksd">&middot;</span>'
                f'<span class="bkt">{tbd}</span></div>')
    def _tie(a, b, tbd_a=None, tbd_b=None, extra=""):
        return f'<div class="bk{extra}">{_slot(a, tbd_a)}{_slot(b, tbd_b)}</div>'

    # Sleeper's t1/t2 are not seed-ordered -- one tie came out 6 above 3.
    # Always put the higher seed on top, here and in the semi-final labels.
    def _byseed(m):
        return sorted((_nm(m["t1"]), _nm(m["t2"])), key=lambda t: _SEED[t])
    _c1 = "".join(_tie(*_byseed(m)) for _, m in sorted(_r1.items()))
    _c1 += "".join(f'<div class="bk bye"><div class="bks">'
                   f'<span class="bksd">{_SEED[t]}</span>'
                   f'<span class="bkt c{cls(t)}">{t}</span>'
                   f'<span class="bkbye">Bye</span></div></div>' for t in _byes)
    _c2 = ""
    for _sm in (3, 4):
        _fa, _fb = _byseed(_bm[_FEED[_sm]])
        _c2 += _tie(_nm(_bm[_sm]["t1"]), None, tbd_b=f'Winner of {_fa} v {_fb}')
    _c3 = _tie(None, None,
               tbd_a=f'Winner of {_nm(_bm[3]["t1"])}&rsquo;s half',
               tbd_b=f'Winner of {_nm(_bm[4]["t1"])}&rsquo;s half', extra=" fin")

    _ties_html = "".join(
        f'<section class="story"><div class="sh"><span class="si">{i}</span>'
        f'<span class="sk">{k}</span><span class="st c{cls(t)}">{t}</span></div>{b}</section>'
        for i, k, t, b in _bties)
    bracket_html = (
        f'  <h2 class="disp">{_bh}</h2>\n  {_bintro}\n'
        '  <div class="bkcols">\n'
        f'    <div class="bkcol"><div class="bkrh">Round one <span>Week {WEEK+1}</span></div>{_c1}</div>\n'
        f'    <div class="bkcol"><div class="bkrh">Semi-finals <span>Week {WEEK+2}</span></div>{_c2}</div>\n'
        f'    <div class="bkcol"><div class="bkrh">Final <span>Week {WEEK+3}</span></div>{_c3}</div>\n'
        f'  </div>\n{_ties_html}\n  {_boutro}\n')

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

# The "Next week" section is dropped entirely in a week with no preview --
# the last regular-season week, where the bracket above already covers what
# happens next and the real week N+1 fixtures do not exist yet.
nextweek_section = ("" if not NEXTWEEK else
 '  <h2 class="disp">Next week</h2>\n'
 f'  <p class="cap">{_nextweek_caption()}</p>\n'
 f'  {nextweek_html}\n')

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
.bkcols{{display:grid; grid-template-columns:repeat(3,1fr); gap:16px; margin:20px 0 4px}}
.bkrh{{font-family:"IBM Plex Mono",monospace; font-size:9.5px; font-weight:600;
  letter-spacing:.13em; text-transform:uppercase; color:var(--ink-3);
  margin:0 0 10px; padding-bottom:6px; border-bottom:1px solid var(--rule);
  display:flex; justify-content:space-between; gap:8px; align-items:baseline}}
.bkrh span{{color:#5D646F; letter-spacing:.08em}}
.bk{{background:var(--surface-2); border:1px solid var(--rule); border-radius:3px;
  padding:10px 12px; margin:0 0 9px}}
.bk.bye{{border-style:dashed; background:none}}
.bk.fin{{border-color:var(--rule-strong)}}
.bks{{display:flex; align-items:baseline; gap:9px}}
.bks+.bks{{border-top:1px solid var(--rule); margin-top:6px; padding-top:7px}}
.bksd{{font-family:"IBM Plex Mono",monospace; font-size:10px; font-weight:600;
  color:var(--ink-3); min-width:12px}}
.bkt{{font-size:14.5px; font-weight:600; flex:1; min-width:0;
  white-space:nowrap; overflow:hidden; text-overflow:ellipsis}}
.bks.tbd .bkt{{font-weight:400; font-size:12.5px; color:var(--ink-3); white-space:normal}}
.bkr{{font-family:"IBM Plex Mono",monospace; font-size:11px; color:var(--ink-3);
  font-variant-numeric:tabular-nums}}
.bkbye{{font-family:"IBM Plex Mono",monospace; font-size:9px; letter-spacing:.12em;
  text-transform:uppercase; color:var(--c12)}}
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

  /* Three bracket columns side by side is 120px a column on a phone, which
     truncates every team name. Stack the rounds instead. */
  .bkcols{{grid-template-columns:1fr; gap:22px}}
  .bkt{{white-space:normal}}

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
{bracket_html}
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
{nextweek_section}

  <footer>Source: Sleeper API, pulled {DATED}. Efficiency is points scored as a share of the highest-scoring legal lineup that roster could have started.</footer>
</div>
</body>
</html>
'''
publish(f"week-{WEEK}.html", HTML)
