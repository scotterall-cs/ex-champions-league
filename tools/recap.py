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

WEEK = 16
SEASON = "2026"
DATED = "31 December 2026"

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

 ("The Skin",135.44,"Uncle Rico",80.14,True),

 ("Kids College Funds",116.04,"YoSoyFiesta",110.68,False),

 ("maxhagler",113.26,"vaught12",94.52,False),

 ("Roughnecks",109.98,"Team bxkeegan",77.78,False),

 ("scert",94.00,"Win One for the Lipper",80.84,False),

 ("Table Smashers",85.54,"Cooking With Friends",58.84,False),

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

EFF=[("Roughnecks",97.9,2.40),

 ("Kids College Funds",95.6,5.28),

 ("YoSoyFiesta",92.2,9.30),

 ("The Skin",91.6,12.40),

 ("vaught12",89.7,10.80),

 ("Table Smashers",81.0,20.00),

 ("scert",80.5,22.74),

 ("maxhagler",78.4,31.24),

 ("Win One for the Lipper",76.5,24.80),

 ("Uncle Rico",73.2,29.40),

 ("Team bxkeegan",70.1,33.10),

 ("Cooking With Friends",64.1,32.90)]

TOP=[(30.10,"Samaje Perine","RB","The Skin"),

 (26.30,"George Pickens","WR","maxhagler"),

 (26.14,"Josh Allen","QB","The Skin"),

 (22.70,"Jaxon Smith-Njigba","WR","Table Smashers"),

 (22.70,"Ashton Jeanty","RB","Roughnecks")]

DUDS=[(-0.10,"Tommy Tremble","TE","Roughnecks"),

 (0.00,"Drake London","WR","Cooking With Friends"),

 (0.00,"Saquon Barkley","RB","Win One for the Lipper"),

 (0.00,"Tucker Kraft","TE","Team bxkeegan")]

TRADES=[(1,"Armstrong","",0.00,"2026 R9; 2026 R10","Dan","",0.00,"2026 R11; 2026 R8"),

 (8,"Max","Sam LaPorta (TE); George Pickens (WR); Vikings (DEF)",239.20,"2027 R11; 2027 R14","Joe","Keon Coleman (WR); TreVeyon Henderson (RB); Browns (DEF)",37.40,"2027 R4; 2027 R6"),

 (11,"Sam","Garrett Wilson (WR)",59.70,"","Greg","Mike Evans (WR)",47.60,"2027 R3"),

 (11,"Sam","Josh Allen (QB)",138.20,"","Greg","Brock Purdy (QB)",99.22,"2027 R2"),

 (12,"Sam","",0.00,"2027 R14; 2027 R15","Greg","",0.00,""),

 (12,"Scott","Rico Dowdle (RB)",17.60,"2027 R5","Greg","Kenneth Walker III (RB)",66.40,"2027 R9"),

 (12,"Tyler","Bhayshul Tuten (RB)",38.80,"2027 R2","Armstrong","Amon-Ra St. Brown (WR)",65.20,"2027 R4")]

STORIES = [
 ("&#129657;","The two men who didn&rsquo;t play","The Skin",
  "Sam went into Sunday with <b>five names on the injury report</b> and two of them were his starting "
  "running backs &mdash; Bijan Robinson (knee) and Chase Brown (ankle), both Questionable, both inside "
  "the 114.38 he was projected to score. <b>He started neither.</b> Both finished the week on 0.00; "
  "they never took a snap. In their place went <b>Samaje Perine for 30.10</b> &mdash; the highest score "
  "anybody in this league got from anybody all week &mdash; and Brian Robinson Jr. for 4.20. "
  "He scored <b>135.44</b>, beat his projection by 21.06, and won by <b>55.30</b>, the biggest margin "
  "of the playoffs and the eighth-biggest of the 94 games played this season. It is his "
  "<b>third-best week of the year</b>, and three of his four best have now come in a row."),
 ("&#128167;","Greg lost two receivers and then benched the replacements","Uncle Rico",
  "Greg had no decision to make: Mike Evans (achilles) and Davante Adams (hamstring, IR) were ruled "
  "out before the week began. <b>All he had to do was replace them.</b> He started Harrison Wallace III "
  "for 7.00 and Keenan Allen for 11.40. Sitting on his bench, not playing: <b>Caleb Douglas 22.00</b> "
  "&mdash; the man last week&rsquo;s preview named as the replacement &mdash; <b>Jakobi Meyers 13.60</b>, "
  "and at running back <b>Braelon Allen 19.50</b>, while Kyle Monangai took the flex for 7.30. "
  "That is <b>29.40 left against his own best lineup</b>, a 73.2% week, third-worst of the twelve. "
  "Brock Purdy managed 4.64. The total was <b>80.14</b>, the <b>second-worst score of his season</b>, "
  "in the one week he could not afford it. The injuries cost him two receivers. The bench cost him "
  "the game twice over."),
 ("&#127922;","Both men gambled on the injury report. Only one of them lost","vaught12",
  "Taylor did everything the report asks of you. <b>Jayden Daniels</b> (arm) was Questionable and he "
  "started him: 13.42. <b>Tyler Warren</b> (concussion) was Questionable and he started him too: "
  "<b>17.80</b>, the best score in his lineup. A man came back from a head injury and was Taylor&rsquo;s "
  "most productive starter. He set <b>89.7%</b> of his best lineup. <b>He lost by 18.74.</b> "
  "What beat him was Parker Washington in the flex for <b>0.90</b>, Javonte Williams for 5.40, and "
  "&mdash; a detail only this league could produce &mdash; a <b>kicker on his bench outscoring his "
  "starting kicker</b>, Chase McLaughlin 14.00 to Matt Gay 9.00."),
 ("&#128142;","Max did the opposite and got away with it","maxhagler",
  "Josh Jacobs was Questionable with an illness. Max <b>started him</b>, in the flex, and got "
  "<b>4.60</b>. <b>D&rsquo;Andre Swift scored 21.00 on the bench.</b> Sam LaPorta started at tight end "
  "for 4.00 while Dalton Kincaid went 14.60 in reserve. Max left <b>31.24 against his optimal lineup</b> "
  "&mdash; a 78.4% week, fifth-worst of twelve &mdash; and <b>missed his own projection by 14.24</b>. "
  "He won by 18.74 anyway. That is what the best roster in the league buys you: <b>the right to be "
  "wrong</b>. It is a privilege he will not have on Sunday."),
 ("&#127973;","What the injury report was actually worth","The week",
  "Nine listed players across the four semi-finalists. <b>The three who started scored 13.42, 17.80 "
  "and 4.60.</b> The six who did not scored nothing at all, because five of them were not playing and "
  "the sixth was Puka Nacua on IR. <b>Not one listed player decided a game.</b> Every one of the four "
  "results was settled by healthy players sitting on benches &mdash; 72.50 of them on Max&rsquo;s, "
  "66.50 on Greg&rsquo;s. The injury report is theatre. The lineup page is where the season is lost."),
 ("&#127891;","&rsquo;11 is eliminated from the championship","The class war",
  "Greg was the last man standing from the class of 2011 and he went out by <b>55.30</b>. "
  "<b>Both finalists are &rsquo;12</b> &mdash; Max and Sam &mdash; and so the 2026 title belongs to "
  "2012 whatever happens on Sunday. The only cross-class game of the week was the one that did it, "
  "and &rsquo;12 won it. The season ledger stays <b>24&ndash;22</b> and the all-time stays "
  "<b>69&ndash;65 to &rsquo;11</b>, because the books close on the regular season &mdash; but the "
  "trophy does not care about the books."),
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
CALLOUT = ("&#129746;","The Roughnecks corner","Still by request",
 "<p>Joe scored <b>109.98</b> on Sunday. His three best scores of the season are now <b>114.10</b> "
 "(week 15), <b>112.78</b> (week 5) and that one &mdash; which is to say <b>two of his three best "
 "weeks have landed in the fortnight after his season ended</b>. He averaged 81.79 across the regular "
 "season. He has beaten that by 32.31 and 28.19 since it stopped mattering.</p>"
 "<p>It gets better. In week 16 he set <b>97.9% of his best possible lineup and left 2.40 on the "
 "bench</b> &mdash; <b>the best-managed roster of anybody in the league this week</b>, ahead of all "
 "four semi-finalists, ahead of the man who went 11&ndash;3. The team that finished <b>2&ndash;12</b> "
 "with the fewest points scored and the most conceded is currently the best-run outfit in this "
 "competition.</p>"
 "<p>And his reward for it: <b>he cannot finish last.</b> He scored too much. In a toilet bowl that "
 "is a disqualifying offence, and Joe &mdash; who had the worst season of the twelve by every measure "
 "that exists &mdash; has been thrown out of the race for last place for being too good at fantasy "
 "football. He plays Scott on Sunday for a placing neither of them will mention again.</p>"
 "<p>He requested this corner. We are four weeks past the point where he could have been enjoying "
 "it.</p>")
SELLOUT = ("&#128184;","The sellout watch","Closed, in profit, with a body",
 '<p>Eight weeks of this section were an account of a man who sold his future for nothing. '
 'It ends with him knocking the buyer out of the playoffs using the players he bought.</p>'
 '<div class="sledger">'
 '<span class="sl">Players Sam sent Greg have scored</span><span class="sv">146.82</span>'
 '<span class="sl">Players Sam got back have scored</span><span class="sv">197.90</span>'
 '<span class="sl net">The deal, so far</span><span class="sv net">&plus;51.08</span>'
 '</div>'
 '<p>A week ago that number was <b>&plus;7.48</b>. In the semi-final <b>Josh Allen scored 26.14 and '
 'Garrett Wilson 22.10</b> &mdash; <b>48.24 between them, both of them Greg&rsquo;s former property</b> '
 '&mdash; while Brock Purdy returned 4.64 for Greg and Mike Evans, injured, returned <b>0.00</b>. '
 'A <b>43.60 swing in a single afternoon</b>, in the game that ended Greg&rsquo;s season.</p>'
 '<p>Greg still holds Sam&rsquo;s second and third-round picks for 2027, and on the current evidence '
 'he will need them.</p>')
PLAYOFFS = None
BRACKET = None
CHAMPS = ("Championship week",
 "<p class=\"lede\">Two games left that anybody wants to win, and one that nobody does. "
 "The championship bracket is down to <b>Max and Sam</b>, neither of whom has ever won this "
 "league. The consolation bracket is down to <b>Brian and Tom</b>, and runs the other way "
 "round &mdash; whoever scores less on Sunday finishes twelfth.</p>",
 "")
TOILET = ("Who is finishing last",
 "<p>The consolation bracket in this league is a <b>toilet bowl</b>, and it runs backwards: "
 "<b>the lower score advances</b>. You win it by losing. That holds in all <b>19 completed "
 "consolation games across 2024, 2025 and this season</b>, and the generator now asserts it "
 "before it will draw a bracket. <i>Last week&rsquo;s brief had this the wrong way round and said "
 "Tyler and Detrick had gone through; they had scored the most, which is how you go out. "
 "That page has been corrected.</i></p>"
 "<p>So Tyler posted 118.66 and was eliminated. Detrick posted 108.98 and was eliminated. "
 "<b>Tom (83.96) and Brian (84.98) advanced</b>, and last week they did it again &mdash; Tom losing "
 "80.84 to Scott&rsquo;s 94.00, Brian losing 77.78 to Joe&rsquo;s 109.98. Two men who have now won "
 "four games between them by scoring as little as possible.</p>"
 "<div class=\"tbwrap\">"
 "<div class=\"tbcard\"><div class=\"tbh\"><span class=\"bkt c11\">Team bxkeegan</span>"
 "<span class=\"pvp\">91.04</span></div>"
 "<p>84.98, then 77.78. <b>And he has no tight end.</b> Tucker Kraft is his only one and Kraft is "
 "on IR, so Brian will put <b>eight players into a nine-man lineup</b> &mdash; which, in a game you "
 "win by scoring less, is arguably the shrewdest piece of management all year. "
 "The lower projection is his. <b>Brian is favoured to finish last.</b></p></div>"
 "<div class=\"tbcard\"><div class=\"tbh\"><span class=\"bkt c11\">Win One for the Lipper</span>"
 "<span class=\"pvp\">95.46</span></div>"
 "<p>83.96, then 80.84. Tom has the lower floor of the two &mdash; his <b>37.46 in the regular "
 "season is the worst single score anybody posted in 2026</b> &mdash; so if he can find that again "
 "at the right moment the wooden spoon is his. He has Mahomes projected at 19.96, which is "
 "precisely the problem.</p></div>"
 "</div>"
 "<p>And the punchline: <b>the worst team in this league is not in the last-place game.</b> "
 "Joe finished <b>2&ndash;12</b> with the <b>fewest points scored (1145.04)</b> and the "
 "<b>most conceded (1631.80)</b> &mdash; worst record, worst offence, worst defence &mdash; and he "
 "is out of the toilet bowl because he scored 114.10 and 109.98 in the only two weeks when being "
 "bad would have paid. Detrick, meanwhile, posted <b>58.84</b> in the fifth-place game, "
 "<b>the worst score of his season</b>, and won it.</p>")
PREVIEW = ("The final: what to watch",
 "<p>Sunday, week 17. Projections are the best lineup each roster can legally field, with "
 "anyone who cannot play removed. Across weeks 11&ndash;16 this projection has missed by an "
 "average of <b>17.01 points per team per week</b> and the higher-projected side has won "
 "<b>25 of 34</b> &mdash; so a six-point edge is a lean, not a forecast.</p>",
 {("maxhagler","The Skin"):
  "<p><b>Neither of these two has ever won this league.</b> Max has reached one final, in 2022, "
  "and lost it to Taylor. Sam has never reached one at all &mdash; thirteen seasons, best finishes "
  "fourth in 2017 and fourth in 2022. Somebody gets a first title on Sunday.</p>"
  "<p><b>The mismatch.</b> Max scored <b>1767.54</b> in the regular season, the most any team has "
  "managed in the Sleeper era, <b>265.86 more than Sam&rsquo;s 1501.68</b>. Max was 11&ndash;3 and "
  "the first seed; Sam was <b>7&ndash;7</b> and the fifth, and only got in on the final day.</p>"
  "<p><b>The counter.</b> Sam has left <b>76.20</b> points against his optimal lineup all season, "
  "<b>the fewest in the league</b>. Max has left <b>287.08</b>, <b>the most</b> &mdash; nearly four "
  "times as much. In the semi-finals it was 12.40 against 31.24. The best roster in the league is "
  "being driven by its worst manager, and that has not mattered until now.</p>"
  "<p><b>Form.</b> Max has outscored Sam in <b>nine of sixteen weeks</b>, including the only time "
  "they met: <b>148.68&ndash;110.36 in week five</b>, a 38.32 win. But Sam has beaten him on the "
  "scoreboard <b>three weeks running and by more each time</b> &mdash; by 3.30, then 11.34, then "
  "22.18. Max has gone 136.54, 121.20, 113.26. Sam has gone 139.84, 132.54, 135.44, three of his "
  "four best weeks of the year, consecutively.</p>"
  "<p><b>Health.</b> For the first time in a month there is almost nothing here. Max&rsquo;s two "
  "listed men are both out of his best lineup anyway. Sam has only Puka Nacua, and &mdash; this is "
  "the part that matters &mdash; <b>Bijan Robinson and Chase Brown are off the report and both "
  "start</b>, having both sat out the semi-final he won by 55.</p>"
  "<p><b>Four things to watch.</b> <b>1.</b> Quarterback: <b>Josh Allen 24.96 projected against "
  "Jordan Love 18.52</b>, and Allen has gone 33.54 and 26.14 in the two playoff rounds. "
  "<b>2.</b> Max&rsquo;s flex. He has left a better option on his own bench in <b>nine of "
  "sixteen weeks</b> and <b>124.80 points</b> with it, 16.40 of that last Sunday. "
  "<b>3.</b> The tight ends &mdash; "
  "LaPorta 8.04 against Fannin 9.89, with Kincaid at 6.79 if he is cleared. <b>4.</b> Whether Max "
  "sets his lineup at all. It is the only category in which he has been beaten this season, and "
  "it is the only one Sam has ever won.</p>"},
 "<p class=\"cap\">Projected margin 5.96 to Max. The average miss is 17.01. Treat it as a coin "
 "flip with a lean.</p>")
PREVIEW_TIES = [("maxhagler","The Skin")]
NEXTWEEK = []
CLASS_WK=(1,0); CLASS_PPG=(97.52,95.64); CLASS_SEASON=(24,22); CLASS_ALLTIME=(65,69)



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
    _RID = {v: k for k, v in ROSTER.items()}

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

    # Round-one winners. Sleeper does not advance the bracket promptly -- a
    # full day after round one finished, every tie still had w = null -- so the
    # winner is taken from the round's actual scores. It is only derived when
    # the two teams genuinely met this week (same matchup_id), which stops the
    # last regular-season week, where no bracket tie has been played, from
    # inventing results. Where Sleeper HAS filled w in, the two must agree.
    _wkm = json.load(urllib.request.urlopen(
        f"https://api.sleeper.app/v1/league/{_LEAGUE}/matchups/{WEEK}"))
    _wkpts = {m["roster_id"]: round(float(m.get("points") or 0), 2) for m in _wkm}
    _wkmid = {m["roster_id"]: m.get("matchup_id") for m in _wkm}
    _R1W = {}
    for _mid, _m in _r1.items():
        _a, _b = _m["t1"], _m["t2"]
        if _wkmid.get(_a) is not None and _wkmid.get(_a) == _wkmid.get(_b):
            _R1W[_mid] = _a if _wkpts[_a] > _wkpts[_b] else _b
            if _m.get("w"):
                assert _m["w"] == _R1W[_mid], (
                    "bracket says m%d was won by %s, the scores say %s"
                    % (_mid, ROSTER[_m["w"]], ROSTER[_R1W[_mid]]))
    if _R1W:
        print("  bracket: round one decided from scores -- "
              + ", ".join(f"{ROSTER[v]} through" for v in _R1W.values()))

    def _slot(team, tbd=None, pts=None, lost=False):
        if team:
            return (f'<div class="bks{" beat" if lost else ""}">'
                    f'<span class="bksd">{_SEED[team]}</span>'
                    f'<span class="bkt c{cls(team)}">{team}</span>'
                    f'<span class="bkr">{f"{pts:.2f}" if pts is not None else _REC2[team]}</span>'
                    '</div>')
        return ('<div class="bks tbd"><span class="bksd">&middot;</span>'
                f'<span class="bkt">{tbd}</span></div>')
    def _tie(a, b, tbd_a=None, tbd_b=None, extra="", scores=None, won=None):
        _pa = _pb = None
        if scores:
            _pa, _pb = scores
        return (f'<div class="bk{extra}">'
                f'{_slot(a, tbd_a, _pa, won is not None and won != a)}'
                f'{_slot(b, tbd_b, _pb, won is not None and won != b)}</div>')

    # Sleeper's t1/t2 are not seed-ordered -- one tie came out 6 above 3.
    # Always put the higher seed on top, here and in the semi-final labels.
    def _byseed(m):
        return sorted((_nm(m["t1"]), _nm(m["t2"])), key=lambda t: _SEED[t])
    _c1 = ""
    for _mid, _m in sorted(_r1.items()):
        _a, _b = _byseed(_m)
        if _mid in _R1W:
            _c1 += _tie(_a, _b, scores=(_wkpts[_RID[_a]], _wkpts[_RID[_b]]),
                        won=ROSTER[_R1W[_mid]])
        else:
            _c1 += _tie(_a, _b)
    _c1 += "".join(f'<div class="bk bye"><div class="bks">'
                   f'<span class="bksd">{_SEED[t]}</span>'
                   f'<span class="bkt c{cls(t)}">{t}</span>'
                   f'<span class="bkbye">Bye</span></div></div>' for t in _byes)
    _c2 = ""
    for _sm in (3, 4):
        _opp = _R1W.get(_FEED[_sm])
        if _opp:
            _c2 += _tie(_nm(_bm[_sm]["t1"]), _nm(_opp))
        else:
            _fa, _fb = _byseed(_bm[_FEED[_sm]])
            _c2 += _tie(_nm(_bm[_sm]["t1"]), None, tbd_b=f'Winner of {_fa} v {_fb}')
    SEMIS = [(_nm(_bm[_sm]["t1"]), _nm(_R1W[_FEED[_sm]]))
             for _sm in (3, 4) if _FEED[_sm] in _R1W]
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

# ---------------------------------------------------------------------------
# THE SEMI-FINAL PREVIEW. A dedicated block at the top for the week that is
# coming rather than the one that has gone. You write the prose and nothing
# else -- every number is fetched:
#   * the ties come from SEMIS, which the bracket derived above
#   * projected points are Sleeper's own projections for the preview week,
#     read with the scoring field that matches this league (rec = 0.5, so
#     half-PPR), summed over the best legal lineup each roster could field
#   * injuries come from the player map's injury_status
# Players who cannot play are dropped from the projected lineup. The first
# draft of this did not do that and had Greg starting two receivers who are
# not playing, which flattered precisely the team the injuries hurt most.
# Set PREVIEW = None in any week with no fixture to preview.
# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# Championship week. Both brackets, in whatever state they are actually in.
#
# The consolation bracket in this league is a TOILET BOWL -- the LOWER score
# advances, so its "winner" finishes last. Last week's brief got this wrong
# and said Tyler and Detrick had gone through; they had scored the most and
# were therefore out. Nothing here assumes the direction: it is asserted
# against every completed consolation game in 2024, 2025 and this season.
# ---------------------------------------------------------------------------
NL = chr(10)
champs_html = ""
SEMIS_PLAYED = []
if CHAMPS:
    _ch, _cintro, _coutro = CHAMPS
    _SEED = {r[0]: i for i, r in enumerate(STAND, 1)}
    _RID = {v: k for k, v in ROSTER.items()}
    _nm = lambda rid: ROSTER[rid] if rid else None

    def _jget(u):
        return json.load(urllib.request.urlopen("https://api.sleeper.app/v1/" + u))
    def _brk(lid, kind):
        return {m["m"]: m for m in _jget(f"league/{lid}/{kind}_bracket")}

    _R1W_WEEK = WEEK - 1          # round one is the week before the semi-finals
    _SCW = {w: {m["roster_id"]: round(float(m.get("points") or 0), 2)
                for m in _jget(f"league/{_LEAGUE}/matchups/{w}")}
            for w in (_R1W_WEEK, WEEK)}

    # -- assert the direction of each bracket, empirically, before drawing it --
    _PRIOR = (("2024", "1125051564969459721"), ("2025", "1250184185579048960"))
    def _direction(lid, kind, pw):
        """+1 if the higher score advances in this bracket, -1 if the lower does."""
        sc = {w: {m["roster_id"]: round(float(m.get("points") or 0), 2)
                  for m in _jget(f"league/{lid}/matchups/{w}")} for w in range(pw, pw + 3)}
        seen = set()
        for m in _brk(lid, kind).values():
            if not m.get("w"):
                continue
            w_, l_ = m["w"], m["l"]
            wk = pw + m["r"] - 1
            if w_ not in sc.get(wk, {}) or l_ not in sc[wk]:
                continue
            seen.add(1 if sc[wk][w_] > sc[wk][l_] else -1)
        return seen
    _REGW = _jget(f"league/{_LEAGUE}")["settings"]["playoff_week_start"]
    _dirs = {"winners": set(), "losers": set()}
    for _lbl, _lid in _PRIOR + ((SEASON, _LEAGUE),):
        for _kind in ("winners", "losers"):
            _d = _direction(_lid, _kind, _REGW)
            assert len(_d) <= 1, (
                f"{_lbl} {_kind} bracket is inconsistent about which score advances: {_d}")
            _dirs[_kind] |= _d
    assert _dirs["winners"] == {1}, (
        f"the championship bracket should advance the HIGHER score, got {_dirs['winners']}")
    assert _dirs["losers"] == {-1}, (
        f"the consolation bracket should advance the LOWER score, got {_dirs['losers']}")
    print("  champs: direction verified across 2024, 2025 and %s -- championship "
          "advances the higher score, consolation advances the LOWER" % SEASON)

    _WB, _LB = _brk(_LEAGUE, "winners"), _brk(_LEAGUE, "losers")

    # Every played tie must match the scores Sleeper itself reports.
    for _kind, _bk, _want in (("championship", _WB, 1), ("consolation", _LB, -1)):
        for _m in _bk.values():
            if not _m.get("w"):
                continue
            _wk = _R1W_WEEK + _m["r"] - 1
            _a, _b = _SCW[_wk][_m["w"]], _SCW[_wk][_m["l"]]
            assert (1 if _a > _b else -1) == _want, (
                f"{_kind} m{_m['m']}: {ROSTER[_m['w']]} {_a} advanced over "
                f"{ROSTER[_m['l']]} {_b}, which contradicts the verified direction")

    def _slot(team, tbd=None, pts=None, lost=False, note=None):
        if not team:
            return ('<div class="bks tbd"><span class="bksd">&middot;</span>'
                    f'<span class="bkt">{tbd}</span></div>')
        _r = note if note is not None else (f"{pts:.2f}" if pts is not None else "")
        return (f'<div class="bks{" beat" if lost else ""}">'
                f'<span class="bksd">{_SEED[team]}</span>'
                f'<span class="bkt c{cls(team)}">{team}</span>'
                f'<span class="bkr">{_r}</span></div>')

    def _tie(m, wk, extra="", tbd_a=None, tbd_b=None):
        """One bracket card from a Sleeper tie, higher seed on top."""
        _t1, _t2 = m.get("t1"), m.get("t2")
        if not _t1 or not _t2:
            return f'<div class="bk{extra}">{_slot(None, tbd_a)}{_slot(None, tbd_b)}</div>'
        a, b = sorted((_nm(_t1), _nm(_t2)), key=lambda x: _SEED[x])
        done = bool(m.get("w"))
        pa, pb = (_SCW[wk].get(_RID[a]), _SCW[wk].get(_RID[b])) if done else (None, None)
        wn = _nm(m["w"]) if done else None
        return (f'<div class="bk{extra}">'
                f'{_slot(a, pts=pa, lost=done and wn != a)}'
                f'{_slot(b, pts=pb, lost=done and wn != b)}</div>')

    def _col(cards, head, sub):
        return (f'<div class="bkcol"><div class="bkrh">{head} <span>{sub}</span></div>'
                f'{cards}</div>')

    def _render(bk, title, note, final_label, placings):
        _r1 = {k: m for k, m in bk.items() if m["r"] == 1 and not m.get("p")}
        _r2 = {k: m for k, m in bk.items() if m["r"] == 2 and not m.get("p")}
        _r3 = {k: m for k, m in bk.items() if m["r"] == 3 and m.get("p") == 1}
        _plc = {k: m for k, m in bk.items() if m["r"] in (2, 3) and m.get("p") and m["p"] != 1}
        _byes = sorted({_nm(m[k]) for m in _r2.values() for k in ("t1", "t2")
                        if m.get(k)} -
                       {_nm(m[k]) for m in _r1.values() for k in ("t1", "t2") if m.get(k)} -
                       {_nm(m["w"]) for m in _r1.values() if m.get("w")},
                       key=lambda x: _SEED[x])
        c1 = "".join(_tie(m, _R1W_WEEK) for _, m in sorted(_r1.items()))
        c1 += "".join(f'<div class="bk bye"><div class="bks">'
                      f'<span class="bksd">{_SEED[x]}</span>'
                      f'<span class="bkt c{cls(x)}">{x}</span>'
                      f'<span class="bkbye">Bye</span></div></div>' for x in _byes)
        c2 = "".join(_tie(m, WEEK) for _, m in sorted(_r2.items()))
        c3 = "".join(_tie(m, WEEK + 1, extra=" fin") for _, m in sorted(_r3.items()))
        # Placement games get their own strip. Dumping them into the third
        # column put the fifth-place game, played in week 16, under a heading
        # that said Week 17.
        side = ""
        for _, m in sorted(_plc.items(), key=lambda kv: kv[1].get("p", 9)):
            wk = _R1W_WEEK + m["r"] - 1
            side += (f'<div class="bkside">'
                     f'<div class="bkrh">{placings.get(m.get("p"), "Placing")} '
                     f'<span>Week {wk}</span></div>{_tie(m, wk)}</div>')
        return (f'  <h3 class="bkh">{title}</h3>{NOTE_P % note}' +
                '  <div class="bkcols">' + NL +
                f'    {_col(c1, "Round one", "Week %d" % _R1W_WEEK)}' + NL +
                f'    {_col(c2, "Semi-finals", "Week %d" % WEEK)}' + NL +
                f'    {_col(c3, final_label, "Week %d" % (WEEK + 1))}' + NL +
                '  </div>' + NL +
                (f'  <div class="bksides">{side}</div>' + NL if side else ""))

    NOTE_P = '<p class="cap">%s</p>' + NL
    champs_html = (f'  <h2 class="disp">{_ch}</h2>' + NL + f'  {_cintro}' + NL +
                   _render(_WB, "The championship bracket",
                           "Highest score wins. Scores shown are what each side "
                           "actually posted; the faded line is the team that went out.",
                           "Final", {3: "Third place", 5: "Fifth place"}) +
                   _render(_LB, "The consolation bracket",
                           "A toilet bowl: the <b>lower</b> score advances, so the "
                           "faded line is the team that scored most and escaped. "
                           "Whoever wins the last game finishes bottom of the league.",
                           "Last place", {3: "Also on Sunday", 5: "Already settled"}) +
                   f'  {_coutro}' + NL)

    # the ties still to be played, for the preview block
    SEMIS_PLAYED = [tuple(sorted((_nm(m["t1"]), _nm(m["t2"])), key=lambda x: _SEED[x]))
                    for m in _WB.values()
                    if m["r"] == 3 and m.get("p") == 1 and m.get("t1") and m.get("t2")]
    print("  champs: week %d final is %s" % (WEEK + 1, SEMIS_PLAYED))

toilet_html = ""
if TOILET:
    _th, _tbody = TOILET
    toilet_html = f'  <h2 class="disp">{_th}</h2>' + NL + f'  {_tbody}' + NL

preview_html = ""
if PREVIEW:
    _TIES = PREVIEW_TIES if PREVIEW_TIES else SEMIS
    assert _TIES, "PREVIEW needs decided ties; none were supplied"
    _vh, _vintro, _vprose, _voutro = PREVIEW
    _VW = WEEK + 1
    _lg = json.load(urllib.request.urlopen(f"https://api.sleeper.app/v1/league/{_LEAGUE}"))
    _SLOTS = [x for x in _lg["roster_positions"] if x != "BN"]
    _FIELD = {1.0: "pts_ppr", 0.5: "pts_half_ppr"}.get(
        _lg["scoring_settings"].get("rec"), "pts_std")
    _PL = json.load(urllib.request.urlopen("https://api.sleeper.app/v1/players/nfl"))
    def _ppos(p): return (_PL.get(p) or {}).get("position")
    def _pnm(p):
        d = _PL.get(p) or {}
        return d.get("full_name") or d.get("last_name") or p
    def _pinj(p): return (_PL.get(p) or {}).get("injury_status") or ""
    def _pbody(p): return (_PL.get(p) or {}).get("injury_body_part") or ""
    _CANTPLAY = {"Out", "IR", "PUP", "Suspended", "Doubtful", "NA", "DNR", "Sus"}
    _PJ = {p: float((v or {}).get(_FIELD) or 0.0) for p, v in json.load(
        urllib.request.urlopen(
            f"https://api.sleeper.app/v1/projections/nfl/regular/{SEASON}/{_VW}")).items()}
    _ROS = {r["roster_id"]: (r.get("players") or []) for r in json.load(
        urllib.request.urlopen(f"https://api.sleeper.app/v1/league/{_LEAGUE}/rosters"))}

    def _bestline(players):
        pool = {}
        for p in players:
            if _pinj(p) in _CANTPLAY: continue
            pool.setdefault(_ppos(p), []).append((_PJ.get(p, 0.0), p))
        for k in pool: pool[k].sort(reverse=True)
        used, picks = set(), []
        for slot in [x for x in _SLOTS if x != "FLEX"]:
            c = [x for x in pool.get(slot, []) if x[1] not in used]
            if c: used.add(c[0][1]); picks.append((slot, c[0][1], c[0][0]))
        for _ in [x for x in _SLOTS if x == "FLEX"]:
            fl = sorted([x for k in ("RB", "WR", "TE") for x in pool.get(k, [])
                         if x[1] not in used], reverse=True)
            if fl: used.add(fl[0][1]); picks.append(("FLEX", fl[0][1], fl[0][0]))
        return picks

    _PROJ, _STARTERS = {}, {}
    for _t in [x for tie in _TIES for x in tie]:
        _pk = _bestline(_ROS[_RID[_t]])
        _PROJ[_t] = round(sum(x[2] for x in _pk), 2)
        _STARTERS[_t] = {x[1] for x in _pk}

    def _injrows(team):
        out = []
        for p in _ROS[_RID[team]]:
            st = _pinj(p)
            if not st: continue
            out.append((p in _STARTERS[team], _PJ.get(p, 0.0), p, st))
        out.sort(key=lambda r: (not r[0], -r[1]))
        return out

    _cards = ""
    for _a, _b in _TIES:
        _hi = max(_PROJ[_a], _PROJ[_b]); _lo = min(_PROJ[_a], _PROJ[_b])
        _rows = ""
        for _t in (_a, _b):
            _ij = _injrows(_t)
            _chips = "".join(
                f'<span class="ichip{" ic-out" if st in _CANTPLAY else " ic-q"}">'
                f'{_pnm(p)} <em>{st}{(" &middot; " + _pbody(p)) if _pbody(p) else ""}</em></span>'
                for inl, pj, p, st in _ij[:6])
            _rows += (
                f'<div class="pvt{" pvfav" if _PROJ[_t] == _hi else ""}">'
                f'<div class="pvh"><span class="bksd">{_SEED[_t]}</span>'
                f'<span class="bkt c{cls(_t)}">{_t}</span>'
                f'<span class="pvp">{_PROJ[_t]:.2f}</span></div>'
                f'<div class="pvi">{_chips or "<span class=\'ichip ic-ok\'>No one listed</span>"}</div>'
                '</div>')
        _cards += (f'<div class="pvcard"><div class="pvm">{_rows}</div>'
                   f'<p class="pvgap">Projected margin <b>{_hi - _lo:.2f}</b></p>'
                   f'{_vprose.get((_a, _b), "")}</div>')
    preview_html = (f'  <h2 class="disp">{_vh}</h2>\n  {_vintro}\n'
                    f'  <div class="pvwrap">{_cards}</div>\n  {_voutro}\n')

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
.bkh{{font-family:"Bodoni Moda",Georgia,serif; font-size:23px; font-weight:600; letter-spacing:-.01em; margin:30px 0 2px; padding-top:18px; border-top:1px solid var(--rule)}}
.bkh+.cap{{margin:0 0 4px}}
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
.bks.beat{{opacity:.45}}
.bksides{{display:grid; grid-template-columns:repeat(2,1fr); gap:16px; margin:14px 0 4px}}
.bksides .bkrh{{margin-bottom:8px}}
.tbwrap{{display:grid; grid-template-columns:1fr 1fr; gap:16px; margin:18px 0 6px}}
.tbcard{{border:1px solid var(--rule); border-radius:3px; padding:15px 16px; background:var(--surface-2)}}
.tbh{{display:flex; align-items:baseline; gap:10px; padding-bottom:9px; border-bottom:1px solid var(--rule)}}
.tbcard p{{font-size:15.5px; color:var(--ink-2); margin:11px 0 0}}
.pvwrap{{display:grid; grid-template-columns:1fr 1fr; gap:16px; margin:20px 0 4px}}
.pvcard{{border:1px solid var(--rule); border-radius:3px; padding:15px 16px; background:var(--surface-2)}}
.pvm{{display:grid; gap:11px}}
.pvt{{border-left:2px solid var(--rule-strong); padding-left:11px}}
.pvt.pvfav{{border-left-color:var(--c11)}}
.pvh{{display:flex; align-items:baseline; gap:9px}}
.pvp{{font-family:"IBM Plex Mono",monospace; font-size:16px; font-weight:600;
  font-variant-numeric:tabular-nums; margin-left:auto}}
.pvi{{display:flex; flex-wrap:wrap; gap:5px; margin-top:7px}}
.ichip{{font-family:"IBM Plex Mono",monospace; font-size:9.5px; line-height:1.35;
  padding:3px 6px; border-radius:2px; background:#23272F; color:var(--ink-2)}}
.ichip em{{font-style:normal; color:var(--ink-3)}}
.ichip.ic-out{{background:#33222A; color:#D98A98}}
.ichip.ic-q{{background:#332C19; color:#D4B05E}}
.ichip.ic-ok{{color:var(--ink-3)}}
.pvgap{{font-family:"IBM Plex Mono",monospace; font-size:10px; letter-spacing:.1em;
  text-transform:uppercase; color:var(--ink-3); margin:13px 0 0;
  padding-top:10px; border-top:1px solid var(--rule)}}
.pvcard p:not(.pvgap){{font-size:15.5px; color:var(--ink-2); margin:11px 0 0}}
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
  .pvwrap{{grid-template-columns:1fr; gap:14px}}
  .tbwrap{{grid-template-columns:1fr; gap:14px}}
  .bksides{{grid-template-columns:1fr; gap:14px}}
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

{champs_html}
  <h2 class="disp">The semi-finals</h2>
  <p class="cap">Nine men on the injury report. Not one of them decided a game.</p>
  {story_html}
  {sellout_html}
{toilet_html}
  {callout_html}
{preview_html}
  <h2 class="disp">Scoreboard</h2>
  <p class="cap">Highest score wins &mdash; except in the three consolation games, where the <b>lower</b> score advances and &lsquo;def&rsquo; means the loser of the bracket tie.</p>
  <ul class="games">{game_rows}</ul>





  <h2 class="disp">Who set their lineup</h2>
  <p class="cap">Share of the best lineup that roster could have started &middot; points left on the bench</p>
  <ul class="eff">{eff_rows}</ul>

  <h2 class="disp">Best and worst</h2>
  <div class="cols">
    <div><p class="cap">Top starts</p><ul class="plist">{top_rows}</ul></div>
    <div><p class="cap">Started anyway</p><ul class="plist">{dud_rows}</ul></div>
  </div>



{trades_html}

  <footer>Source: Sleeper API, pulled {DATED}. Efficiency is points scored as a share of the highest-scoring legal lineup that roster could have started.</footer>
</div>
</body>
</html>
'''
publish(f"week-{WEEK}.html", HTML)
