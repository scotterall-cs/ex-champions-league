# Weekly recap — how to build it

Everything needed to produce a week's recap lives in this repo. Run it every Tuesday once Monday Night Football is final.

## The sequence

```bash
python tools/pull.py <week>          # emits every data block, ready to paste
#   incl. WORST (lowest scores ever) and THRU_WEEK / GAMES_EACH for the headers
# paste the blocks into tools/recap.py, tools/recordbook.py, tools/build.py
# add the week's one-line summary to tools/weeks.json
python tools/build.py                # -> 2011-vs-2012.html
python tools/recordbook.py           # -> record-book.html
python tools/recap.py                # -> week-<n>.html
python tools/make_index.py           # -> index.html
python tools/verify.py <week> week-<week>.html    # MUST pass
#   9 checks, incl. the standfirst (check 9) and the full next-week slate
git add -A && git commit && git push
```

**If `verify.py` reports any failure, do not commit.**

**Check 9 (standfirst)** fails if the page's `<p class="sub">` is another week's summary — the bug that shipped four times — and, from week 7 on, if it does not equal this week's `tools/weeks.json` entry. Weeks 2–6 predate the shared source and are exempt from the equality half only. Both halves were tested against a deliberately tampered page before being trusted.
 It prints `DO NOT PUBLISH`. Fix the page or stop and report; never push a failing page.

Before starting, confirm the week is actually final: `tools/pull.py` warns if the NFL leg suggests games are still outstanding.

## What you write yourself

`pull.py` gives you every number. You write only the prose:

- **`STORIES`** in `recap.py` — four items, `(emoji, kicker, team, body)`. The subject must be a team name from the roster map, or any string if the story covers more than one team (the colour falls back to neutral).
- **`CALLOUT`** — the Roughnecks corner. See below.
- **Wide tables must stack on a phone.** The base CSS sets `white-space:nowrap` on every cell and `overflow-x:auto` on `.tablewrap`, so on a 375px screen the playoff table's “What it needs” column and the ledger's “Pts since”/“Picks in” scrolled off the right edge and were invisible. Both wrappers now carry `stack`, which turns each row into a card below 660px. Check any new wide table at mobile width.
- **Do not write `\00a0` inside recap.py's f-string.** Python reads it as an octal escape and emits a NUL byte into the HTML, not a CSS unicode escape. Use the literal character.
- **`PLAYOFFS`** — a one-off playoff-picture table rendered above the scoreboard. Statuses must come from enumerating every remaining outcome, never from reasoning about the table by eye: `scratchpad/playoffs.py` ran all 64 week-14 combinations and found Dan already safe at 7–7 on points for, which no amount of squinting at the standings would have shown. Set `PLAYOFFS = None` to drop it.
- **`BRACKET`** — the playoff bracket, for the last regular-season week only; `PLAYOFFS` and `BRACKET` replace each other. You write the intro, the four deep-dive blocks and the outro. **You do not write the bracket itself**: `recap.py` fetches it from `league/<id>/winners_bracket` and derives the seeds from `STAND`, which is already ordered record-then-points-for. Four guards abort the build — the field must be the top six, the byes must be seeds 1 and 2, round one must be seeds 3–6, and the semi-final feed is confirmed against both completed seasons. Set `BRACKET = None` in every other week.
  - **Sleeper's `t1`/`t2` are not seed-ordered.** The week-14 draft first rendered a tie as “6 vaught12” above “3 Kids College Funds”. Sort every tie by seed before rendering.
  - **Sleeper omits `t1_from`/`t2_from` on the semi-finals while they are unplayed**, so which round-one tie each bye team inherits cannot be read off the live bracket. It is read back off the 2024 and 2025 brackets instead (in both, semi `m3` took the winner of `m2` and `m4` took `m1`) and asserted, so a layout change stops the build rather than publishing a wrong draw.
- **`PREVIEW`** — the dedicated preview block at the top, for the week that is *coming*. You write the intro, one paragraph per tie and the outro; you write no numbers at all. `recap.py` fetches the projections, the rosters and the injury list and computes each side's projected total from the best legal lineup, using the scoring field that matches the league (`rec` 0.5 → `pts_half_ppr`). `verify.py` check 10 recomputes every projected total the page prints and demands an exact match.
  - **Drop anyone who cannot play before projecting.** The first draft left `Out`/`IR` players in, so it had Greg starting Mike Evans (out, achilles) and Davante Adams (IR) — inflating by 6.21 the projection of the one team the injuries actually hurt, and hiding the story. Filter on `injury_status` first, then pick the lineup.
  - **Say how good the projection has been.** It is not a prediction, it is a number with a known error bar: calibrate it against the league's real scores over recent weeks and print the result. At week 15 that was 99.1% of actual, mean absolute error 17.22 a team per week, right about the winner in 20 of 28 games — which is what makes "projected margin 5.19" readable as a coin-flip rather than a forecast.
  - Half-PPR projections do not model this league's first-down and yardage bonuses. Say so in the outro.
- **`SELLOUT`** — the sellout watch, trialled in week 13 at Sam's own request: a running ledger of his trade with Greg and his form since. Set `SELLOUT = None` in any week it has nothing to add. It is about Sam, so it can be as harsh as the numbers allow — but only as harsh as the numbers allow.
- Nothing in the trade ledger. `pull.py` emits `TRADES` with each side's points since the deal; `recap.py` renders it and flags the side ahead. Leave the numbers alone and write the verdict in a story.
- Superlatives. `pull.py` gives you ranked lists &mdash; read them rather than trusting memory.
- **`NEXTWEEK`** — four written-up matchups. The other two are rendered automatically from the fetched schedule under “Also on the slate”, so the page always shows all six; pick the four with the best angles and the rest look after themselves. **Copy the pairings from the bottom of `pull.py` output. Never type them from memory.** `recap.py` fetches the real schedule and aborts if a previewed matchup does not exist.
  - **After the regular season there is nothing to preview.** Sleeper still serves a full six-game "schedule" for week 15, but it is the unplayed regular-season slate, not the bracket — previewing it would have published six fixtures that will never happen. Set `NEXTWEEK = []`; the schedule guard stands down, the “Next week” section disappears, and the bracket covers what happens next. `verify.py` check 6 enforces that a page carries a preview **or** a bracket, never both and never neither.
- The one-line week summary in `tools/weeks.json`.

## Tone

Edgy and provocative. Insults are fine and expected — this is a twelve-man fraternity league that asked for it. But **every jab must be tied to a real number**, because the league checks. Include a "Settle it in the chat" style provocation in the text version aimed at named managers.

Never invent a statistic to make a joke land. If the data doesn't support the angle, change the angle.

## The Roughnecks corner — recurring, do not drop

A highlighted box about **Joe (Roughnecks)**, warm and tongue-in-cheek, tagged "By request". It started in week 4 of 2026 at Joe's request and the league liked it, so it runs every week.

- Always about Joe, win or lose. If he wins, celebrate it properly.
- Every figure real: week-over-week score, his rank that week, lineup efficiency, margin, points against.
- Keep the "By request" tag — it is what stops it reading as pity.
- If a week offers nothing kind, say so briefly rather than inventing a silver lining.

## Standing rules

- Weekly standings carry **Record · Points for · Points against · Optimal** (season optimal = what every lineup would have scored if perfectly set).
- The index keeps the latest week at top with prior weeks beneath, so recaps archive rather than replace.
- Refresh the 2026 row of `build.py` and the all-time tables in `recordbook.py` every week, not just the recap page.
- Any sentence that restates a number in words must be derived, not typed. The class-war captions already compute themselves — leave them that way.

## Things that have gone wrong before

- **Weeks 7–10 all shipped with week 6's standfirst.** The `<p class="sub">` line was hardcoded in `recap.py`'s template, so it never changed while everything around it did. It now reads the same summary from `tools/weeks.json` that the index card uses. Sam spotted it, four weeks late.
- **Two fixtures vanished from the page every week.** `NEXTWEEK` carries four write-ups and the template rendered only those, so two real games were invisible — Sam found his own missing from week 10. The remainder now derive from the fetched schedule.
- **Four invented matchups shipped** because the preview was typed from memory instead of fetched. Hence the schedule guard in `recap.py` and check 6 in `verify.py`.
- **A hardcoded "the gap is down to four"** survived three weeks of regeneration while the real gap moved to seven.
- **A dead check passed silently** — `verify.py` now fails any check that matches zero rows.
- **Sleeper renames players** ("James Cook" became "James Cook III" mid-season), so `verify.py` compares names with suffixes stripped.
- Several stats were wrong on first draft and only caught by checking: a score that "beat four teams" had beaten six; a combined total of "117" was 183.58.
- **`verify.py` cannot check a superlative.** It proves every number is real; it has no idea whether "the fewest in the league" or "the best start ever" is true. Weeks 7 and 8 each shipped a draft with a wrong superlative that passed the gate clean: Greg was called the league's stingiest defence when Brian had conceded less, and a bench total was said to beat eight teams' scores when it beat one. **Rank the list yourself before writing "most", "fewest", "first" or "second-lowest".**
- **Typed header prose rots silently.** The record book claimed "Forty games each" when it was 34, and a footer covering "week 1 of 2026" survived seven weeks. Those strings are now derived from `THRU_WEEK` and `GAMES_EACH`, which `pull.py` emits. Never type them again.
- **Playoff games nearly entered the regular-season record.** 2024 and 2025 are capped at week 14 in `SEASONS`, so an uncapped 2026 would have compared unlike with unlike. Every cumulative figure — standings, class-war season and all-time ledgers, the record book — now stops at `playoff_week_start - 1`, taken from the league. Three separate bugs fell out of adding the cap, all of which would have published wrong numbers:
  - the class PPG divided a **week-14 points total by 15 weeks** and showed 101.56 where the real figure was 108.81 — a fictitious decline;
  - `make_index.py` had its own uncapped copy of the all-time tally, counted week 15's four cross-class playoff games and published **69–69 while every other page said 69–65**;
  - the `if w == WEEK` cross-class test sat inside the cumulative loop, so once that loop stopped short of the current week it silently produced **0–0** and passed. This week's split is now taken from this week's games directly, in both `pull.py` and `verify.py`.
  The lesson is the general one: when you cap a loop, go and find everything that was reading its upper bound.
- **Sleeper does not advance its own bracket promptly.** A full day after round one finished, every tie still had `w: null`. Round-one winners are taken from the round's actual scores — but only where the two teams genuinely met that week (same `matchup_id`), or the last regular-season week would invent results from unrelated fixtures. Where Sleeper has filled `w` in, the two must agree or the build stops.
- **The consolation bracket is a TOILET BOWL: the LOWER score advances.** You win it by losing, and its "winner" finishes last. This holds in all 19 completed consolation games across 2024, 2025 and 2026 — but it was not noticed until week 16, and **week 15 shipped with the result backwards**, saying Tyler and Detrick had gone through when they had scored the most and were therefore out. `recap.py` now derives the direction of *both* brackets from every completed tie in all three seasons and refuses to draw a bracket if it is not what it expects; `verify.py` re-proves it from the scores.
- **The consolation feed order is not stable between seasons.** In 2024 losers `m3` took the winner of `m1`; in 2026 it took the winner of `m2` — the same way round as the championship bracket. A rule derived from prior seasons was therefore wrong for this one. Read `t1`/`t2` off the live bracket once Sleeper has populated it, or take the pairings from the week's `matchup_id`s. **Do not derive the consolation bracket's shape from an earlier year.**
- **Championship week drops the usual format.** `recap.py` carries `CHAMPS` (both brackets, with placement games in their own strip — dumping them in the third column put the fifth-place game under a "Week 17" heading) and `TOILET` (the last-place section). `verify.py` allows a bracket *and* a preview in a playoff week, and skips the standings table and class-war widget when the page does not carry them rather than failing. Outside the playoffs every one of those rules is unchanged.
- **A lambda replacement in `re.sub` does not process escapes.** Pre-doubling backslashes for `re.sub(pat, lambda _: TEXT, ...)` put literal `\\"` into `recap.py` and broke the build. Escape only when the replacement is a plain string.
- **"It has cost him twice" was a guess.** Measured, Max had left a better flex option on his own bench in **nine of sixteen weeks** and 124.80 points with it. If a claim is countable, count it before writing it — the better number is usually also the better joke.
- **A block-swap regex ate five data blocks.** The week-14 patch script matched `^STAND *= *\[.*?\n\]` first; `STAND` closes with `)]` mid-line, so the pattern ran on past `EFF`, `TOP`, `DUDS` and `TRADES` to the `\n]` that closes `STORIES`. Anchor on the first `]` that ends a line (`^NAME *= *\[.*?\]\s*?$`) and assert each block is found before writing anything.
- **The efficiency verdict changes hands.** The record book hardcoded "Tyler manages better than anyone" and stayed wrong after Scott passed him in week 8. It is now computed from `EFF`.

## Roster map

| Team | Manager | Class |
|---|---|---|
| Table Smashers | Tyler (commissioner) | '12 |
| maxhagler | Max | '12 |
| The Skin | Sam | '12 |
| vaught12 | Taylor | '12 |
| Cooking With Friends | Detrick | '12 |
| Kids College Funds | Armstrong | '11 |
| scert | Scott | '11 |
| Roughnecks | Joe | '11 |
| YoSoyFiesta | Dan | '11 |
| Uncle Rico | Greg | '11 |
| Win One for the Lipper | Tom | '11 |
| Team bxkeegan | Brian | '11 |

Sleeper league IDs: 2026 `1389693216323817472` · 2025 `1250184185579048960` · 2024 `1125051564969459721`.
