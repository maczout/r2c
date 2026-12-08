# The earlier record, closed 2026-11-24

*This file has two parts: the record before the owner's brief, closed 2026-11-24 (from
here), and the record from the brief to 0.9.1, closed 2026-12-08 (at the end).*

**This file is history.** It is the record of r2c's work before the owner's brief
(`docs/brief.md`) took effect: the phases, the development and meta-development split, and
the numbered decisions (C1, C2, …; D1 to D93). The work no longer runs this way and none of
it is referred to again. Nothing here governs; where it and the brief differ, the brief is
right. It is kept so that a reader of old commits and logs can resolve a number.

## How it was closed (owner, 2026-11-24, in the brief)

- **The pending end-of-phase decisions are accepted as the developer suggested.** These are
  D74 to D93 below; each is marked "decided, owner 2026-11-24 (the brief)". The suggestion
  in each row is what was accepted.
- **That includes the correction to the US-units shapes (D93).** The shape of the two
  US-units cases is a fall of load just under what the measure counts (1.99 and 1.97 % of
  the peak in r2c against 2.06 and 2.07 % in Response; the measure counts a fall from 2 %),
  not the named limitation. Measured in the session of 2026-11-24 with `tools/falls.py`
  (since removed; in git).
- **The phases and the tiers are gone.** The brief's four priorities replace Must, Should,
  Could and Won't (`docs/measures.md` says which checks each holds). The exit criteria of
  phase A, the bounds of two approaches a part and the rule that each accepted deviation
  needs the owner's decision no longer apply.
- **One override survives**, restated in the brief: the circular column under axial load
  alone keeps r2c's uniform post-peak response (C2, D12 here).
- **What carried over as rules** is in `CLAUDE.md` ("The rules that stay").

## What else is kept beside this file (`docs/history/`)

| What | Where |
|---|---|
| The session logs, 2026-11-15 to 2026-11-24 | `docs/history/log/` |
| The detailed status as it stood | `docs/history/status.md` |
| The interpretation of the results as it stood | `docs/history/verification.md` |
| The end-of-phase review: its specification, the causes, the independent assessments as written | `docs/history/review-spec.md`, `docs/history/review/` |
| What the parked fixtures were | `docs/history/parked-README.md` |

The acceptance file (`docs/acceptance.md`) and the tools of the review are in git only.
Paths and tool names inside these files are as they were when written; many no longer exist.

---

## The owner's summary as it stood on 2026-11-24

**Read this first.** The one page the owner reads each session: where r2c stands, what
"finished" means, and every decision that is open or has been made. The developer keeps it
current at the end of every session (CLAUDE.md, "Ending a session"). Everything else in
`docs/` is the developer's working record and backs this page; it does not replace it.

Last updated: 2026-11-24, by the developer, after the end-of-phase review was built
(log 2026-11-24-04). The section "The end-of-phase review" and the decisions D78 to D93
are new; the rest stands as written at the end of step A-6 (log 2026-11-24-03).

**The review, in short.** Built to the owner's specification (`docs/review.md`) as the
"Review" page of the results site; no kernel change. The 92 checks outside target in the
Must, Should and Could tiers fall into 14 causes. Both Musts are met with accepted
deviations; the Should is not met on either load family. Each cause was assessed a second
time by a separate agent from the evidence alone: it supports the developer's reason on
6, says the evidence does not decide it on 8, and on 7 contradicts a part of it. **One of
those changes the record: the shape of the two US-units cases is not the named
limitation, as D70 says; it is a fall of load a hair under what the measure counts
(D93).** One decision per entry waits for the owner (D78 to D91), with two on the review
itself (D92, D93).

**What changed.** The owner's answers to D69 to D73 are recorded (2026-11-24). Step A-6
(D73) was carried out in the order of the brief. The set is 55 cases (52 before).

- **Part 1, D69: the slopes rule is on.** The run with it on the 52 cases is the
  "before" of this step: 45 checks came inside and 5 went outside against step A-5, as
  measured then. The rising branch is now met on every case.
- **Part 2, the loads group: all three are in the set and meet every Must.** Where the
  axial load acts needed nothing. Shrinkage and the thermal gradient were outside on
  Must views because r2c took the concrete's shrinkage or thermal strain off the strain
  along the member only; the program takes it off across the member too. Read from the
  program and written in (three rules, table "The loads group"). Both cases now have
  every Must and Could view inside; one Should check is left on the shrinkage case
  (D75).
- **The 52 cases are held:** against the "before" run no check on them changed side, and
  r2c's results on them are the same line for line.
- **Part 3:** tables "Which known deviations recur on the cases of step A-6" and "Which
  misses fall under the named limitation (D66)".
- **The parked cases** were run once at the end: nothing moved (Risks).

**Is phase A finished? In the developer's reading, yes for the Musts, and it is the
owner's to close.** Every case in the set meets every Must or has a deviation the owner
has accepted (section "Phase A against its exit criteria, case by case"). The Should on
shear views is not met, and most of what is outside there is one accepted item (D66).
**Four items wait for the owner: D74** (a reading of D69's answer), **D75** (one Should
check on the shrinkage case), **D76** (Should and Could misses that have a record but no
decision of their own) **and D77** (closing phase A, and what stands in the way). Three
new Must checks are left unassessed by the spike test and are listed for review ("The
spike test on the 55 cases").

## Aim

A really good sectional response calculator, interchangeable with r2x. **What exists** is
judged against Response-2000 as documented (the manual, Appendix A of Bentz's thesis).
**How it calculates** is the 1.9.7 program's, read from the binary: where the thesis and the
binary differ, the binary is followed without asking, apart from the owner's overrides in
`docs/acceptance.md` (D34). Bells and whistles are built outside r2c and r2x. (Owner,
2026-11-22.)

## Phases

| Phase | What | State |
|---|---|---|
| **A. Develop the kernel** | On a development set that widens step by step (D41): Newbeam varied in its loads (the 17 cases below), then one variable at a time — shape (step A-1, the seven Quick Define cases), reinforcement (step A-2, five cases), material models (step A-3, eight cases; one softening model, D67), settings of the section, units and material factors (step A-5, 14 cases), then the loads not yet in the set (step A-6, three cases). What is not yet in the set stays parked. | **Now, at its last step in the developer's reading (D77).** 55 cases. Peak and rising branch are met on all; shape on 49; the Must views on 27 of the 28 without shear. Every Must miss is a known deviation the owner has accepted, or the owner's override (D32, D36, C2, D50, D69, D70). The Should on shear views is met on 12 of the 27 shear cases; 65 of the 72 view checks outside on them are the named limitation (D66). Step A-6 (2026-11-24) switched the slopes rule on (D69) and brought the three load cases to the tiers |
| **B. Validate and refine** | The parked cases come back; the test set and targets are reviewed; r2c is held to them. | Not started. Starts when the development set has widened to cover the scope and meets the exit criteria (D1, D2). Then the test set and targets are reviewed with the owner. |

### The development set

**Newbeam (17 cases).** Newbeam as Response defines it, in SI units, with no material factors; only the loads
differ. Confirmed against the fixtures on 2026-11-22: 17 cases.

| Without shear (8) | With shear (9) |
|---|---|
| M | M + V at M/V = 0.5 m |
| −M | M + V at M/V = 1 m |
| N (compression) | M + V at M/V = 2 m |
| N (tension) | V alone |
| N + M increasing together | constant N (−500 kN), then V |
| constant N (−2000 kN), then M | constant N (−500 kN), then M + V |
| constant N (+200 kN), then M | N + M + V increasing together |
| no load | constant M (−50 kNm), then M + V |
| | constant V (50 kN), then M |

**Step A-1, shape (7 cases, owner 2026-11-22, D41):** the Quick Define sections already among
the fixtures — T-beam under M and −M (`tbeam-m`, `tbeam-negm`); column under N, N₀ + M and
M + V (`column-nonly`, `column-n4000-m`, `column-mv`); I-girder under M and M + V
(`igirder-m`, `igirder-mv`). The column under N alone carries the owner's override after its
peak (C2, D12).

All seven have joined the set (owner, 2026-11-22, D44).

**Step A-2, reinforcement (5 cases, proposed by the developer 2026-11-23 to the owner's
brief; D52).** The parked fixtures whose variable is the reinforcement, on shapes already
in the set. Moved into the set in a commit of their own.

| Case | Shape and loads | The variable it tests |
|---|---|---|
| `newbeam-bardep-m` | Newbeam, M | a prestrain of 1 mm/m on the bottom bars (ordinary steel, not strand) |
| `newbeam-bartherm-m` | Newbeam, M | a thermal strain of 0.5 mm/m on the bottom bars |
| `newbeam-nostirrups-mv` | Newbeam, M + V at M/V = 1 m | no transverse reinforcement |
| `newbeam-stirrupdep-mv` | Newbeam, M + V at M/V = 1 m | a prestrain of 1 mm/m on the stirrups |
| `column-interlock-mv` | Column, M + V | interlocking hoops in place of a single hoop |

Not proposed, though they vary the reinforcement: the segmental steel curve and the
draped tendons. r2c refuses both by the owner's decisions (D18, D4), so there is nothing
to bring to the tiers. "Stirrup depth" in the brief: the parked fixture of that name is
the prestrain on the stirrups (its input field is called `dep`); no parked case has
stirrups over part of the depth.

**Step A-3, material models on Newbeam (8 cases, proposed by the developer 2026-11-23 to
the owner's brief; D53, D60).** The parked fixtures whose variable is a material model of
the concrete, on Newbeam. Each was captured three more times through Response first (D57):
all eight repeat exactly. Moved into the set in a commit of their own.

| Case | Loads | The model it tests |
|---|---|---|
| `newbeam-cmod0-m` | M | concrete base curve: linear |
| `newbeam-cmod3-m` | M | concrete base curve: elasto-plastic |
| `newbeam-tstiff1-mv` | M + V at M/V = 1 m | tension stiffening: Vecchio-Collins 1982 |
| `newbeam-tstiff2-mv` | M + V at M/V = 1 m | tension stiffening: Collins-Mitchell 1987 |
| `newbeam-tstiff3-mv` | M + V at M/V = 1 m | tension stiffening: Izumo et al |
| `newbeam-tstiff4-mv` | M + V at M/V = 1 m | tension stiffening: Tamai et al 1987 |
| `newbeam-tstiff6-mv` | M + V at M/V = 1 m | tension stiffening: elasto-plastic |
| `newbeam-tsfactor-mv` | M + V at M/V = 1 m | the tension stiffening factor, 0.5 in place of 1 (with the default model, Bentz 1999) |

The default models (base curve Popovics/Thorenfeldt/Collins, tension stiffening Bentz
1999, softening Collins-Bentz 2011) are what every other case in the set uses. Not
proposed: the given crack spacings (`newbeam-smx-mv`), which Response holds as a setting of
the section and not of a material (D60); the parabolic and segmental base curves and
tension stiffening "none", for which there is no fixture (the last cannot be captured:
Response asks a question first). The softening models are on the I-girder: part 2, D62.

**Step A-3, part 2: one softening model on the I-girder (owner 2026-11-24, D67).**
`igirder-csoft3-m2v`, Vecchio-Collins 1992-A at M/V = 2 m. Moved in at the start of step
A-5, in a commit of its own.

**Step A-5, settings of the section, units, material factors and More Detail (14 cases,
proposed by the developer 2026-11-24 to the owner's brief; D68, D72).** All on Newbeam.
Each was captured three more times through Response first (D57). Moved into the set in a
commit of their own.

| Case | Loads | The setting it tests |
|---|---|---|
| `newbeam-smx-mv` | M + V at M/V = 1 m | crack spacings given (a setting of the section, D60) |
| `newbeam-us` | M | US units in effect (kip, ft, in, psi), on Newbeam's own SI input |
| `newbeam-us-mv` | M + V at M/V = 1 ft | the same, with shear |
| `newbeam-usfile-mv` | M + V at M/V = 1 ft | an input file written in US units |
| `newbeam-usfile-si-m` | M | that file, solved with SI units in effect |
| `newbeam-kgcm` | M | kg and cm in effect |
| `newbeam-kgcmfile-mv` | M + V at M/V = 1 m | an input file written in kg and cm |
| `newbeam-csa` | M | the CSA material factors (0.65 concrete, 0.85 bars, 0.90 strand), as an option |
| `newbeam-csa-mv` | M + V at M/V = 1 m | the same, with shear |
| `newbeam-csafile-m` | M | the CSA factors set in the input file |
| `newbeam-csafile-none-m` | M | the factors set in the file and switched off by the option |
| `newbeam-m-md2` | M | More Detail pressed twice (228 stages where the plain case has 60) |
| `newbeam-m-mdmax` | M | More Detail at its most (327 stages) |
| `newbeam-mv-md2` | M + V at M/V = 1 m | More Detail pressed twice, with shear (130 stages) |

The brief named eleven. The other three (`newbeam-us`, `newbeam-usfile-mv`,
`newbeam-usfile-si-m`) are the remaining parked cases whose variable is the units; the
developer proposed and moved them with the rest (D72). Not proposed: Newbeam with no
input and Newbeam with negative elevations, which are neither a setting nor a unit.

**How the 14 repeat** (measured, `python tools/repeat.py`: the capture the fixture was cut
from and three new ones). 13 repeat exactly, every stage and view. **`newbeam-mv-md2` does
not:** all four captures have the same 130 stages, but 162 to 192 of the 2,732 detail
sections differ, in the last printed digit of a few stages (0.01 % of the curve at
most). None of the compared stages differs. Noted, as D57 asks; the fixture is kept.

**Step A-6, the loads not yet in the set (3 cases; owner 2026-11-24, D73).** All on
Newbeam. Each was captured three more times through Response in step A-5 (D57): all three
repeat exactly. Moved into the set in a commit of their own.

| Case | Loads | The load it tests |
|---|---|---|
| `newbeam-shrink-m` | M | shrinkage of 0.4 mm/m over the depth |
| `newbeam-thermgrad-m` | M | a thermal gradient: 0.3 mm/m at the top, nothing at mid-depth and at the bottom |
| `newbeam-axialloc-nm` | constant N (−1000 kN), then M | where the axial load acts (200 mm above the bottom) |

Parked, kept and not run by default (30 cases): the softening models on the I-girder but
one, no input, negative elevations, the other cases on the T-beam and I-girder, and
Response's sample inputs. They sit in a folder of their own and can be run on request.
Eleven of them need something that has been removed, and r2c refuses them: five since the
removals of D18, six more (all on Response's sample inputs) since D23.

## The end-of-phase review

The owner's specification is `docs/review.md`; the page is "Review" on the results site
(https://maczout.github.io/r2c/review.html once merged; this branch's at
`branches/meta-review/review.html`). It is rebuilt by CI from the committed results, the
developer's grouping (`docs/review/causes.toml`) and the independent assessments
(`docs/review/independent/`, kept as written). The verdict and the headings below are
copied from it by `python tools/review.py --summary`.

<!-- review:begin -->
<!-- Generated by tools/review.py --summary. Do not edit: rerun it. -->

Run of record at `a81d80115f04`; the page is "Review" on the results site. A cell is *met* when every case is inside target on the tier, *met with accepted deviations* when every check outside has the owner's decision, *not met* otherwise.

| | Must | Should | Could |
|---|---|---|---|
| Moment and axial load | **met with accepted deviations**: 26 of 28 cases inside, 2 with accepted deviations | **not met**: 26 of 28 cases inside, 1 with accepted deviations, 1 with a deviation not yet decided | **not met**: 25 of 28 cases inside, 1 with accepted deviations, 2 with a deviation not yet decided |
| Shear | **met with accepted deviations**: 22 of 27 cases inside, 5 with accepted deviations | **not met**: 12 of 27 cases inside, 11 with accepted deviations, 4 with a deviation not yet decided | **met with accepted deviations**: 23 of 27 cases inside, 4 with accepted deviations |

Not itemised above: nothing; every deviation in the Must, Should and Could tiers is in an entry. Won't tier (how a shear response ends): 16 of 25 shear cases are outside the post-peak target; not chased, not itemised.

The entries, worst first (one per cause; the decision asked for each is in the table "The end-of-phase review" under Decisions):

1. Where a stage does not settle, r2c and Response make different tries (the named limitation) · Must · shape differs; views up to 14.3× target · 11 cases, 50 checks · the independent assessment disagrees in part (accepted: D46, D47, D49, D50, D61, D70, D71; pending: D74, D76; asked now: D91)
2. Shear alone: a fall of load at cracking that r2c's curve does not show · Must · shape differs; views up to 20.0× target · 1 case, 15 checks (accepted: D32, D49; asked now: D79)
3. The I-girder with shear: a stage where the top cracks close, which Response does not keep · Must · shape differs · 1 case, 1 check · the independent assessment disagrees in part (accepted: D48, D50, D63; asked now: D84)
4. Axial tension: one rising point fewer before the fall at cracking · Must · shape differs · 1 case, 1 check (accepted: D36; asked now: D80)
5. Elasto-plastic tension stiffening: r2c carries on after Response's last stage · Must · shape differs · 1 case, 1 check · the independent assessment disagrees in part (accepted: D69; asked now: D85)
6. The circular column under axial load alone, after its peak · Must · 20.0× target · 1 case, 11 checks (accepted: C2, D12; asked now: D78)
7. Shear on Crack: a limit line that one program draws and the other does not · Should · 21.3× target · 1 case, 1 check · the independent assessment disagrees in part (accepted: D61; asked now: D86)
8. Transverse bond at the end of the stirrups, outside in Response's own state too · Should · 5.7× target · 4 cases, 5 checks · the independent assessment disagrees in part (accepted: D46, D47, D49, D70; asked now: D90)
9. The I-girder with Vecchio-Collins 1992-A: shear on the crack where the web cracks · Should · 2.7× target · 1 case, 1 check (no decision yet; pending: D76; asked now: D88)
10. Tamai tension stiffening: shear on the crack at the top of the cracked zone · Should · 2.1× target · 1 case, 1 check · the independent assessment disagrees in part (accepted: D61; asked now: D89)
11. Tension stiffening factor 0.5: transverse bond around cracking, on a chart of about 0.1 MPa · Should · 1.3× target · 1 case, 2 checks (accepted: D61; asked now: D87)
12. Shrinkage: transverse bond at the last stage, where the stirrups are in uniform compression · Should · 1.2× target · 1 case, 1 check · the independent assessment disagrees in part (no decision yet; pending: D75; asked now: D83)
13. Axial tension: the Diagonal Spacing chart at cracking · Could · 20.0× target · 1 case, 1 check (no decision yet; pending: D76; asked now: D81)
14. No load: the Longitudinal Average Bond chart · Could · 20.0× target · 1 case, 1 check (no decision yet; pending: D76; asked now: D82)

<!-- review:end -->

**The trend** (measured, each step's run of record read from git at its merge and counted
with today's measure; cases inside every check of the tier, nothing counted as accepted).

| | A-1 | A-1b | A-1c | A-2 | A-3 | A-4 | A-5 | A-6 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Cases in the set | 24 | 24 | 24 | 29 | 37 | 37 | 52 | 55 |
| Must | 19 of 24 | 19 of 24 | 19 of 24 | 25 of 29 | 33 of 37 | 33 of 37 | 46 of 52 | 48 of 55 |
| Should | 14 of 24 | 15 of 24 | 14 of 24 | 21 of 29 | 26 of 37 | 26 of 37 | 37 of 52 | 38 of 55 |
| Could | 14 of 24 | 15 of 24 | 20 of 24 | 23 of 29 | 31 of 37 | 31 of 37 | 43 of 52 | 48 of 55 |

**What changed side** since step A-5 (no review has been held before this one), on the cases in both runs: 3 checks went
outside (two views at the peak of the column with interlocking hoops and the shape with
elasto-plastic tension stiffening: D69, D74), 42 came inside, and three cases joined.

**The independent assessment** (`docs/review.md`, part 3). For each entry a separate agent
with a fresh context was given that entry's evidence file (`python tools/evidence.py`,
kept outside the repository) and `docs/acceptance.md`, and nothing else. It wrote its own
reason first. Only then was it shown the developer's reason and asked for a verdict and a
suggestion. Its files are in `docs/review/independent/`, unedited. That it read nothing
else rests on its instructions, not on a locked-down machine.

- **Verdicts:** supports the developer's reason on 6 entries; the evidence does not
  decide it on 8; contradicts it outright on none.
- **Where it contradicts a part** (seven entries; each is on the page with the
  developer's answer):
  1. *The named limitation, the two Must shapes.* r2c's curves have both falls of load;
     the first is just under what the measure counts. **The assessor is right** (D93).
  2. *Elasto-plastic tension stiffening.* The programs part two stages before Response's
     last, at a stage r2c keeps and Response refuses; r2c does not simply carry on after
     Response has ended. Accepted: it is the named limitation's kind.
  3. *The limit line on Shear on Crack.* The line both programs draw also starts 7.7 mm
     lower in r2c, which is enough by itself; the entry is a difference of state, not of
     the drawing rule. Accepted.
  4. *Transverse bond "at the end of the stirrups".* The charts differ mostly inside the
     depth of the stirrups; the remark that the rule was never checked on a hoop was out
     of date. Accepted: the cause is not known.
  5. *Tamai, shear on the crack.* "One node lower" is not what the chart shows. Accepted.
  6. *Shrinkage, transverse bond.* Response's stirrup stress is off in one block of five
     nodes, which looks systematic, not like where an iteration stops. A fair reading.
  7. *The I-girder's dropped stage.* Response fails at that try in every capture, which
     points to a rule of its solve, not to something outside the input. A fair point.
- **How to read its suggestions.** It suggests "take up again" on 11 of 14. It was told
  to be sceptical and it knows nothing of the bounds (two approaches a part) or of what
  another attempt costs, so read that as "the reason is not proven by the evidence", not
  as advice weighed against the stance in `docs/acceptance.md`. The developer's reading.

**Two things the evidence corrected in this page's own record** (measured while gathering
it, before any assessment):

- D76 says the bond chart of "N + M + V increasing together" at cracking is "a chart of
  0.1 MPa". It is not: the chart reaches 26.8 MPa and the difference is 19 MPa (71.5 %).
  Started from Response's state at the stage before, r2c does not settle there in 16
  passes (`python tools/startfrom.py`), so it is under the named limitation in earnest.
- The Diagonal Spacing chart under tension (D76: "not investigated") is inside in
  Response's own state: the measure sets Response's first cracked stage against r2c's
  last uncracked one. The stage compared, not the chart's rule.

## Progress against the Phase A exit criteria

Cases inside target, counted by `tools/targets.py --counts` (measured). "Step A-5" is that
step's run of record on the 52 cases, with the slopes rule off. "Before" is the same 52
with the rule on (D69), the first run of step A-6. "Now" is the run of record of step A-6
(`docs/verification-results.md`) on the 55 cases.

| Check | Step A-5 (52) | Before: the rule on (52) | Now (55) | Exit tier (D1, D2, D27) |
|---|---:|---:|---:|---|
| Peak | 52 | 52 | 55 of 55 | Must: met |
| Rising branch | 50 | 52 | 55 of 55 | Must: met |
| Shape | 47 | 46 | 49 of 55 | Must (a shear case's ending left out: D25). The six misses are accepted known deviations: tension (D36), V alone (D32), the I-girder with shear (D50), elasto-plastic tension stiffening (D69), the two US-units cases (D70) |
| Views of the stress state, without shear | 24 of 25 | 24 of 25 | 27 of 28 | Must. The miss is the column under N alone after its peak (the owner's override, C2) |
| Post-peak, without shear | 24 of 25 | 24 of 25 | 27 of 28 | Should. The miss is the column under N alone (C2) |
| Views related to shear, and stress-state views with shear | 37 of 52 (13 of the 27 with shear) | 36 of 52 (12 of 27) | 38 of 55 (12 of 27) | Should, not met |
| Views related to cracking | 43 of 52 | 45 of 52 | 48 of 55 | Could |

The 52 cases are held by the no-regression bound: against the "before" run no check on
them changed side (measured, `python tools/changes.py`: 0 in, 0 out), and r2c's records
of them are the same line for line.

### Phase A against its exit criteria, case by case

Asked by the owner for this step: does every case in the set meet the exit criteria or
have an accepted deviation? (Measured on the run of record; the decisions are those
recorded below.)

**Must: yes.** Peak and rising branch are inside on all 55. Each of the seven Must misses
has the owner's decision:

| Case | The Must outside | Accepted by |
|---|---|---|
| Tension (`newbeam-tension`) | shape: one rising point fewer before the fall at cracking | D36 |
| V alone (`newbeam-vonly`) | shape: the fall of load before the peak is 1.2 % of the peak, the measure counts from 2 % | D32 |
| The I-girder with shear (`igirder-mv`) | shape: a stage where the top cracks close that Response drops | D50 (D48), under D66 |
| Elasto-plastic tension stiffening (`newbeam-tstiff6-mv`) | shape: r2c carries on after Response's last stage | D69 |
| The two US-units cases at M/V = 1 ft | shape: one fall of load before the peak where Response has two | D70, under D66 |
| The column under N alone (`column-nonly`) | views after its peak | the owner's override, C2 (D12) |

**Should: not met, and mostly one accepted item.** The endings without shear are inside
on 27 of 28 (C2). The shear views are inside on 12 of the 27 shear cases. On the other 15
there are 72 view checks outside, and 65 of them are the state the two programs reach
(D66; table "Which misses fall under the named limitation"). Of the 17 cases outside on
this tier, 12 have the owner's decision (C2, D32, D46, D47, D49, D50, D61, D70, D71).
**Five do not, and are put to the owner now:** the column with interlocking hoops (D74),
the shrinkage case (D75), and three with a record but no decision of their own (D76).

**Could:** 48 of 55. Outside: the column with shear (D47), the column under N alone (C2),
the two US-units cases (D70), V alone (D32, D49), and two single charts: diagonal spacing
at cracking under tension, and longitudinal bond under no load (both 100 %, one chart
each, not investigated; D76).

**Won't:** how a shear response ends. 17 of the 26 shear responses of the set end as
Response's does (`python tools/ends.py`).

**What stands in the way of closing phase A** (the developer's list; D77):

1. The owner's decision on the named limitation (D66 was recorded "for the owner to
   decide at the end of phase A"): accept it for phase A, or the one further attempt it
   describes.
2. The owner's answers to D74, D75 and D76.
3. Whether the set "covers the scope" (the condition for phase B in the table above).
   Still parked: 14 softening models on the I-girder (two of them proposed in D62 and
   now inside on every Must: Risks), the I-girder and the T-beam at M/V = 2 m, Newbeam
   with no input and with negative elevations (both inside on everything), and the 11
   refused cases. Nothing else in `docs/scope.md` is without a case in the set, but for
   a shrinkage profile of more than three points, which has no capture.

### Step A-6, part by part

| Part | What was done | Outcome |
|---|---|---|
| The owner's answers | D69 to D73 recorded as decided | Below, under "Left by step A-5" |
| 1. D69 | The slopes rule switched on; verify and report rerun on the 52: the "before" run. The regression limit of the elasto-plastic case reset in its own commit | 45 checks in, 5 out against step A-5, as measured there. The failing regression guard on the US-units case passes |
| 2. The loads group | The three cases moved in, in their own commit ("Measurement changes"); the two with Must misses looked at view by view; the program's handling of the concrete's offset read; three rules written | **All three meet every Must.** One Should check left (D75) |
| 3. Which deviations recur; which misses fall under D66 | Two tables below | No known deviation recurs on the three: none has shear. 65 of 72 view misses on the shear cases are D66 |
| The parked cases, run once | The 30 that remain | **Nothing moved** against the parked run with the rule on (Risks) |

### The loads group (part 2)

| Case | At the start of the step | Now | What is left |
|---|---|---|---|
| Where the axial load acts | every check inside | the same (peak −0.02 %, rising branch 0.03 %) | Nothing |
| Shrinkage of 0.4 mm/m | peak −0.02 %, rising branch 0.9 %; **Must views outside** (longitudinal strain 14.6 %, principal tensile strain 15.0 %, principal tensile stress 12.4 %); post-peak 13.1 %; 48 stages for Response's 47 | peak 0.00 %, rising branch 0.00 %; **every Must view inside**; post-peak inside; Response's 47 stages | One Should check at the last stage: transverse bond 6.1 % (D75) |
| Thermal gradient | peak 0.00 %; **Must views outside** (longitudinal strain 23.8 %, principal tensile strain 82 %, steel stress at a crack 57 % at cracking; principal compressive stress 45 % at the peak) | **every view inside** | Nothing |

Measured: the run of record against a run of the three cases on the kernel before the
change (`python tools/viewmisses.py`: 35 views outside at the assessed stages before,
1 after).

**What was wrong, in plain words.** Shrinkage and thermal strain are the strain the
concrete would take up if nothing held it. r2c took that strain off the concrete's
strain along the member and nowhere else. The program holds it at every point as an
offset in both directions, along the member and across it, and three things follow that
r2c did not do (`docs/kernel.md`, "What the concrete's offset does", with the addresses):

1. **Across the member the concrete wants to shrink or expand too, and the stirrups hold
   it.** So the program works out a transverse strain and a stirrup stress at every such
   point even with no shear on the section, and its charts show them (under the thermal
   gradient the stirrups carry 46 MPa at their top end before any load cracks the
   section). The strain charts show the whole strain, offset included.
2. **The flexural tension zone is where the concrete's own strain is tension**, not
   where the section's strain is. With shrinkage the zone is deeper than the neutral
   axis says, and the limit the crack check puts on the concrete's tension applies over
   more of the depth. This is what had put the shrinkage case's moment 1 % high where
   its bars yield, and given it one stage more than Response.
3. **The strength at which the faces crack counts the restrained shrinkage like a
   prestress.** The program fits a straight line to the profile's points and adds its
   force and moment, as if fully restrained, to those of the prestressed bars. With it
   the limit line of the thermal case's Principal Tensile Stress chart is Response's to
   the fourth decimal.

Two smaller things came with them: the grey envelope of the Transverse Strain chart
starts from the offsets at the two faces, and a profile given by more than three points
is read as the program reads it (three points at a time; no case has one, so nothing
compares it).

None of this acts where the concrete has no shrinkage or thermal strain: the 52 cases'
results are unchanged to the last digit.

### Which known deviations recur on the cases of step A-6

The owner asked for this (D41). The three new cases are all under moment (one with a
constant axial load), without shear.

| Known deviation | On the three cases of step A-6 |
|---|---|
| How a shear response ends (a Won't, D1); the named limitation (D66) and its effects (D47, D48, D61, D70, D71); D32 (V alone); D38, D39, D46, D49 | Not tested: no new case has shear |
| D36 (tension), C2 (the column under N) | Not tested: no new case has those loads |
| D35 (the last-stage point under N + M) | Does not recur: all three are inside at their last stage (the axial-load case 0.4 % at most) |
| A spike of Response's Principal Tensile Stress chart at the peak (the spike test, D56) | **Recurs on all three**, as on the CSA and More Detail cases of step A-5: a real spike that r2c has too (table "The spike test on the 55 cases") |
| New: the tolerance of Response's transverse solve shows on the bond chart | Once: the shrinkage case at its last stage, 6.1 % (D75) |

What the pattern says (the developer's reading): the loads group was a matter of rules
not yet read, not of states that do not settle. Once read, the two cases agree stage for
stage, as the moment cases of the earlier steps do.

### Which misses fall under the named limitation (D66)

Measured, `python tools/sources.py VERIFY_OUT --archive ARCHIVE --inputs … --by-case`:
r2c put into Response's own state at every view check outside target on a shear case of
the set, at the stages assessed. "The state": inside there, so the miss is in the state
r2c reached and falls under D66. "Flat": Response's load changes by under 1 % of its peak
around the stage (the tool's own threshold, for sorting).

| Case | View checks outside | The state, on a flat part | The state, elsewhere | Not the state | The owner's decision |
|---|---:|---:|---:|---:|---|
| The column with shear | 11 | 10 | 0 | 1: transverse bond at the peak (28.5 %; 12.5 % in Response's state) | D47, D50 |
| The column with interlocking hoops | 2 | 2 | 0 | 0 | none yet: came with D69 (D74) |
| The I-girder with shear | 1 | 0 | 1 | 0 | D46 |
| The I-girder with Vecchio-Collins 1992-A | 1 | 0 | 0 | 1: shear on the crack where the web cracks (13.5 %) | none of its own (D76) |
| M/V = 0.5 m | 7 | 4 | 2 | 1: transverse bond at the peak (14.3 %) | D49, D46 |
| M/V = 2 m | 1 | 1 | 0 | 0 | D46 |
| "M constant, then M + V" | 1 | 1 | 0 | 0 | none of its own (D76) |
| "N + M + V increasing together" | 1 | 0 | 1 | 0 | none of its own (D76) |
| V alone | 14 | 0 | 14 | 0 | D32, D49: one stage, compared across cracking |
| Tension stiffening factor 0.5 | 3 | 1 | 2 | 0 | D61 |
| Tamai | 1 | 0 | 0 | 1: shear on the crack at one node (10.4 %) | D61 |
| Elasto-plastic | 1 | 0 | 1 | 0 | D61 |
| CSA factors, M + V | 2 | 2 | 0 | 0 | D71 |
| US units, M + V | 13 | 8 | 3 | 2: transverse bond at a fall and at the peak | D70 |
| US file, M + V | 13 | 9 | 3 | 1: transverse bond at the peak | D70 |
| **The 15 shear cases outside** | **72** | **38** | **27** | **7** | |

So 65 of the 72 fall under D66 (the state reached), and the seven that do not are two
things: transverse bond at the stirrups' end (five checks; D46's kind) and shear on the
crack (two). Of the curve checks, three shapes fall under D66 (the I-girder with shear
and the two US-units cases). The other three shape misses do not: tension (D36: a
different solve, written and off), V alone (D32: a fall just under what the measure
counts) and elasto-plastic tension stiffening (D69: how the response ends).

On the 28 cases without shear 13 view checks are outside: ten on the column under N
alone (C2), one on the shrinkage case (D75), and the two single Could charts of D76.

### The spike test on the 55 cases

Measured, `python tools/unstable.py VERIFY_OUT --list`. Of 2,961 view checks 2,308 are
tested and 14 are left unassessed (10 on the 52 cases, as before); all 14 are checks r2c
is inside on. By tier, inside, outside and unassessed: Must 673, 7, 8 of 688; Should
1,497, 68, 3 of 1,568; Could 692, 10, 3 of 705. No case's result in any tier changes
against no rule.

**The Must checks left unassessed, for the owner's review** (the rule asks for this). The
five on the 52 cases stand as they were (`column-n4000-m` at cracking, `newbeam-n2000-m`,
`newbeam-csa`, `newbeam-csafile-m` and `newbeam-m-md2` at their peaks). **Three are new,**
one on each load case, all on the same chart at the peak:

| Case | Response's stage | View | Response's departure from the blend of its neighbours | Its two neighbours apart | r2c's difference |
|---|---|---|---:|---:|---:|
| Where the axial load acts | 42 (peak) | principal tensile stress | 42.2 % | 4.5 % | 3.9 % |
| Shrinkage | 43 (peak) | principal tensile stress | 37.2 % | 3.1 % | 0.4 % |
| Thermal gradient | 54 (peak) | principal tensile stress | 40.9 % | 3.1 % | 0.1 % |

The one new Should is the thermal case's transverse bond at cracking (6.0 %, 5.0 %, r2c
0.0 %). As in step A-5 these are real spikes of Response's chart at its peak stage, and
r2c has the same spike, so leaving them out hides nothing.

### Step A-5, part by part

| Part | What was done | Outcome |
|---|---|---|
| 1. D67 | `igirder-csoft3-m2v` moved into the set, in its own commit; verify and report rerun: the "before" run, 38 cases | Peak −3.0 %, rising branch 3.7 %, shape the same. Should and Could outside: 13 views at its peak, 6 to 16 % |
| 2. The I-girder's shear views where the web cracks | One approach: the program's routine for the slopes of the compressive stress, read; written fresh; held to Response's own calculated shear stress on every shear capture before any run | **Found: a rule.** Written and off (D69, table below) |
| 3. The 14 settings cases | Proposed, captured three times, moved in; units checked first; one rule for the material factors | **12 of 14 meet every Must.** The two US-units shear cases are outside on rising branch and shape (D70). Should outside on three shear cases (D70, D71) |
| 4. The loads not yet in the set | The three captured three times; not moved | **Left for step A-6**, and done there ("The loads group") |
| 5. Which deviations recur | Table below | The flat peak and the named limitation recur on three of the seven new shear cases; the rest do not |
| The parked cases, run once | The 33 that remain | **Nothing moved** against the run at the end of step A-4 (Risks) |

### The slopes rule (part 2 of step A-5; D69)

**On since step A-6** (owner, 2026-11-24). What follows is as written at the end of step
A-5, when it was off; the run with it on is now the "before" run of step A-6 and gave the
same figures, with one correction: the two Should checks of the CSA shear case do not
come inside with it (D71).

**What it is.** In the shear calculation each node of the section has a stiffness, and
part of it is how the concrete's compressive stress changes with the compressive strain
and with the tension across it (the softening). r2c measured both changes on its own
stress relation. The program has formulas for them, and its formulas are not always the
slope of its own stress relation: for four of the softening models it counts no softening
slope at all, for the others it leaves out a secondary effect, and for one (Vecchio-Collins
1992-B) its formula has the sign the other way from the relation's slope. All of this is taken
over as read (`docs/kernel.md`, "The slopes of the compressive stress").

**The check it was held to** (measured, `python tools/flowset.py`: r2c put into
Response's own state at every stage of every shear capture, 46 cases; counted are the
2,007 stages at which Response's own calculated shear stress is within 2 % of its state).

| | Stages where r2c's calculated shear stress is more than a point further off than Response's own |
|---|---:|
| As r2c was | 309 |
| With the program's slopes | 80 |
| of those 80: a case's first stage, under next to no load | 25 |
| of those 80: three softening models (Maekawa, Mehlhorn, Porasz-Collins), 1 to 1.5 points off | 54 |

By case: the I-girder with Vecchio-Collins 1992-A 14 stages to 1; with the default
softening at M/V = 2 m 13 to 1; with Hsu-Zhang 44 to 1; Newbeam at M/V = 0.5 m 11 to 0;
the two US-units cases 18 and 17 to 0. Newbeam at M/V = 1 m and its variants agreed
before and agree now.

**What it moves, switched on** (measured: verify runs from a copy of the tree with the
rule on, `python tools/changes.py`, `tools/targets.py`, `tools/earlyends.py`,
`tools/ends.py`, `tools/limits.py`).

| | Rule off (the run of record) | Rule on |
|---|---|---|
| Checks that change side, the 52 cases | | **45 in, 5 out** |
| The I-girder with Vecchio-Collins 1992-A (D67), views at its peak | 13 outside, 6 to 16 %; peak −3.0 % | 1 outside (shear on the crack, 13.5 %); peak +0.1 % |
| M/V = 0.5 m, views at its peak and fall of load (D49, D46) | 17 outside, up to 15.5 % | 7 outside, 5.0 to 14.3 %; post-peak 8.1 to 3.1 % |
| The US-units cases, views | 42 outside | 26 outside |
| "M constant, then M + V", shear stress and shear on the crack at the peak | 8.6, 16.7 % | 0.3, 1.0 % |
| The US-units cases, rising branch (a Must) | 12.7, 8.2 % | **4.4, 2.2 %: inside** |
| The US-units cases, peak | −1.6, −1.2 % | −0.1, +0.2 % |
| The regression guard on the US-units case (1.3 % on the peak) | fails (1.4, 1.6 %) | passes |
| **Newbeam with elasto-plastic tension stiffening, shape (a Must)** | the same as Response's | **different** (below) |
| The column with interlocking hoops, two views at its peak (Should) | 2.2, 2.7 % | 5.5, 9.0 % |
| V alone, post-peak (how a shear response ends) | 3.6 % | 41 % |
| Shear responses that end as Response's does, the 52 | 18 of 26 | 17 of 26 |
| Checks that change side, the 33 parked | | 116 in, 42 out |
| D62's diagnostics: Vecchio-Collins 1986 | peak −0.6 %, rising 2.0 %, shape outside | **+0.0 %, 0.6 %, shape the same** |
| Hsu-Zhang 1998 | −0.8 %, 6.9 %, shape outside | **+0.4 %, 0.3 %, shape the same** |
| The parked I-girder that ends early (Kaufmann-Marti) | peak −10.7 % | +0.0 %, inside on peak, rising branch and shape |
| Mehlhorn on the I-girder | peak +5.4 % | **ends early, peak −13.2 %** |
| Vecchio-Collins 1982 on the I-girder, rising branch | 2.1 % | 22.3 % |
| The I-girder at M/V = 2 m, default softening, shape | the same | different (a fall of load before the web cracks) |
| Parked cases inside on peak, rising branch and shape | 10 of 22 | 12 of 22 |

**The one Must that goes outside.** With elasto-plastic tension stiffening Response's
curve reaches 219.1 kN, falls to 192.7, and its last stage is back at 212.4. r2c without
the rule reaches 219.6 kN and stands still. With the rule r2c reaches 219.6, falls to
192.7 as Response does, and then recovers to 222.6 kN, 1.4 % above its first top. The
measure then reads r2c's peak after the fall ("cracking, fall, peak") where Response's is
before it ("cracking, peak"). The peak is inside (+1.6 %), the rising branch 0.2 %. So
r2c follows Response one stage further than before and then carries on where Response's
response ends. Whether that is the ending of a shear response (a Won't, D1) or a
different shape is the owner's to say.

### The 14 cases of step A-5

| Case | Musts | Should | What is left |
|---|---|---|---|
| Crack spacings given, M + V | met (peak +0.07 %, rising branch 0.06 %) | met | How the response ends (a Won't): both fall, Response's to 88 % |
| US units, M | met (0.00 %, every view inside) | met | Nothing |
| kg and cm, M | met (0.00 %) | met | Nothing |
| US file solved in SI, M | met (0.00 %) | met | Nothing |
| kg-cm file, M + V | met (0.00 %, 0.01 %) | met | It ends as Response's does |
| CSA factors, M (option, and in the file) | met, **after one rule** (below): the limit line of principal tensile stress at the last stage 11.3 to 0.0 % | met | Nothing |
| CSA in the file, switched off, M | met (0.00 %) | met | Nothing |
| CSA factors, M + V | met (−0.06 %, 0.07 %) | **two checks outside** at its peak: shear stress 11.9 %, transverse bond 11.0 % | Those two (D71). It ends as Response's does |
| More Detail, M (twice, and most) | met (0.00 %, 0.02 and 0.03 %) | met | Nothing |
| More Detail, M + V | met (+0.04 %, 0.04 %) | met | It ends as Response's does |
| **US units, M + V at 1 ft** | **rising branch 12.7 %, shape different**; peak −1.6 % | 26 checks outside | D70 |
| **US file, M + V at 1 ft** | **rising branch 8.2 %, shape different**; peak −1.2 % | 16 checks outside | D70 |

**Units are reading and printing** (measured, `python tools/unitcheck.py`: two records
set side by side after conversion to SI).

- *Response's own captures.* Under M, the US and the kg-cm responses are the SI response:
  the same 60 stages, peaks 0.00 % apart, curves within 0.03 %. With shear at M/V = 1 m
  the kg-cm file gives 38 stages for 43 and a peak 0.2 % higher (the file's numbers are
  rounded in its own units). At M/V = 1 ft, a diagnostic capture of Newbeam in SI at
  M/V = 0.3048 m was made for this: Response's SI and US responses agree to the peak
  within 1.0 % and end differently (52 and 57 stages); its two US responses (units as an
  option, and in the file) differ from each other by 5 to 15 % on the way up.
- *r2c* converts on reading and on writing and calculates in one set of units, so its
  US response is its SI response by construction.
- *In Response's own states* r2c differs by the same amounts on the SI and the US capture
  at M/V = 1 ft (shear stress 0.71 and 0.71 %, 5.27 and 5.26 %; transverse bond 2.93 and
  2.92 %): nothing in the rules depends on the units.

So the misses of the two US-units cases are not units. They are this load: M/V = 1 ft
is under the depth, the curve has two falls of load before its peak, and the top is flat
(0.2 % over the last stages).

**The rule for the material factors** (in the kernel; `docs/kernel.md`, "The longitudinal
reserve over a tension zone"). Where the bars crossing a crack limit the concrete's
tension, the program compares the bars' capacity with two moments of the concrete in the
tension zone, and takes those two without the concrete's material factor, although the
limits themselves carry it. Without factors nothing changes. With the CSA factors the
limit line of the Principal Tensile Stress chart at the last stage of the two moment
cases came from 11.3 % to 0.0 %.

**The two US-units cases against the named limitation** (measured: Response's own tries
read from the running program, `python tools/rtrace.py`, and r2c's beside them, `python
tools/tries.py`; D65: a diagnostic, not reference data). r2c makes Response's first 27
tries one for one (29 with the slopes rule on). At the next, Response's solve of a stage
gives up and r2c's keeps a stage that has not settled after 16 passes (error 2.8 %):
the first kind of the table "Where r2c's tries part from Response's". From there the two
are on different stages, r2c has one fall of load where Response has two, and that is
the shape. Of the 44 view checks outside on the three new shear cases with misses, 39 are
inside when r2c is put into Response's own state (21 of them on a flat part), 4 are not
(shear stress at the second fall of load, which is the slopes rule; transverse bond at
three stages, 7 to 18 %), 1 cannot be computed in a lone state (`python tools/sources.py`).

### Which known deviations recur on the cases of step A-5

The owner asked for this (D41). The 15 new cases: one softening model on the I-girder,
and the 14 settings cases, seven of them with shear.

| Known deviation | On the 15 cases of step A-5 |
|---|---|
| How a shear response ends (a Won't, D1) | **Recurs on three of the eight shear cases:** the I-girder with Vecchio-Collins 1992-A (Response's falls to 17 % of the peak, r2c's stands still) and the two US-units cases (Response's ends at its peak, r2c's stands still). The other five end as Response's does |
| The named limitation (D66), with its effects: views on a flat peak (D47) | **Recurs on three:** the two US-units cases (their shape and most of their 42 view misses; the top is flat within 0.2 %) and the CSA shear case (two views at its peak, 0.2 and 0.0 % in Response's own state; r2c's stage there has not converged, 1.1 % against 1 %). Recorded under it, not chased |
| A stage Response does not put in (D48) | Does not recur |
| D32 (V alone), D36 (tension), C2 (the column under N) | Not tested: no new case has those loads |
| D35 (the last-stage point under N + M) | Does not recur |
| D38: a limit line one program draws and the other does not | Does not recur |
| D39: the stirrups' memory of yielding | No miss points to it |
| D46: transverse bond at the stirrups' end | **Recurs on the two US-units cases** (18.8 and 19.8 % at the peak; 18.0 and 10.4 % in Response's own state, so not the state) and on the CSA shear case as part of the flat peak |
| D49: views at the peak of M/V = 0.5 m | Not on the new cases. On that case itself the slopes rule would bring 10 of its 17 view misses inside (D69) |
| The I-girder's shear views where the web cracks (step A-4, Risks) | **Shear stress: explained, the slopes rule** (D69). **Shear on the crack: not settled.** With the rule on it is still 13.5 % off on the case in the set, as it is with r2c in Response's own state (13.6 %). One approach was allowed; recorded as a known deviation (`docs/status.md`) |

What the pattern says (the developer's reading): the settings themselves are right.
Units, More Detail, given crack spacings and the factors under moment agree to the last
digit or nearly. What is outside is on the shear cases, and is the same two things as
before: a state that does not settle, and one rule of the shear calculation that was not
the program's.

### Step A-4, the flat peak (D64)

**Where the misses come from** (measured, `python tools/sources.py`: r2c put into
Response's own state at every view check outside target on a shear case).

| | View checks outside | Inside in Response's own state (the state reached, not a rule) | of those, on a flat part of the curve | Outside there too | Cannot be computed in a lone state |
|---|---:|---:|---:|---:|---:|
| The 20 shear cases of the set | 53 | 50 | 25 | 3 | 0 |
| The 24 parked shear cases | 362 | 318 | 193 | 34 | 10 |
| Together | 415 | 368 (89 %) | 218 | 37 (9 %) | 10 |

The 34 on the parked cases that are *not* the state are nearly all one thing on the
I-girder with softening models (shear stress and shear on the crack where the web
cracks, 8 to 15 % off). That is a separate item, not looked into (Risks).

**Where r2c's tries part from Response's** (measured on 16 cases: Response's own tries
read from the running program, r2c's beside them). A "try" is one target the stage
control works on; it is kept as a stage or it fails.

| The first thing r2c does differently | Cases | Which |
|---|---:|---|
| Response's solve of a stage gives up where r2c finds a state | 7 | Newbeam M/V = 1 m; the factor 0.5; Tamai; N + M + V; the I-girder with shear (the stage of D48); softening 9 and 14 |
| A stage that has not settled after 16 passes is kept by one program and refused by the other, by its error against 3 % or its load against the largest so far | 4 (and 1 the other way about) | Elasto-plastic; M/V = 0.5 m; softening 2 and 3 (V alone) |
| A target a few thousandths off | 2 | The column with shear; "M constant, then M + V" |
| Not looked into | 2 | Softening 12; M/V = 2 m |

Up to that point r2c is on Response's stages: on the cases above between 6 and 54 tries
agree, on Newbeam 31 to 49. After it the two are on different stages, and on a flat peak
that is a different state. Two things seen on the way (detail in `docs/kernel.md`):

- **On a flat peak Response's own answer is not single-valued.** With the factor 0.5 it
  solves the same target three times running and gets 193.19, 193.46 and 193.19 kN; the
  peak of that case is the middle one.
- **Response's result depends on something besides the input.** Under the tracer, which
  only slows the program, two cases gave another number of stages than in their
  captures (M/V = 2 m: 80 for 88; V alone: 53 for 52). This is D63's non-repeatability
  seen from another side.

**Step A-4 against the run at the start** (the run of record of step A-3 and the parked
run made then; measured, `tools/changes.py`, `tools/viewmisses.py`, `tools/earlyends.py`,
`tools/ends.py`).

| | At the start | Now |
|---|---|---|
| D47: the column with shear, views at its peak | 11 outside (9 Must or Should), 6 to 28 % | The same |
| D61: the five Should checks | 106 %, 10.6 %, 7.0 %, 5.2 %, 6.7 % | The same |
| Parked I-girders that end early | 1 of 16 (softening 12) | 1 of 16 (softening 12) |
| Shear responses that end as Response's does | 22 of 43 (14 of 19 on the set, 8 of 24 parked) | 22 of 43 |
| Checks that changed side, the 37 cases | | 0 in, 0 out |
| Checks that changed side, the 48 parked | | 0 in, 0 out |
| D62's three, as diagnostics: softening 2 (Vecchio-Collins 1986) | peak −0.6 %, rising 2.0 %, shape outside | The same |
| softening 14 (Hsu-Zhang 1998) | −0.8 %, 6.9 %, shape outside | The same |
| softening 3 (Vecchio-Collins 1992-A) | −3.0 %, 3.7 %, shape the same | The same |

The brief speaks of 50 shear responses; `tools/ends.py` counts 43 (19 on the set, where
"V constant, then M" is not counted as a shear response, and 24 parked; six that were
parked at the time of the brief are now in the set).

With the second approach switched on (not kept), on the 37 cases: 18 checks in and 14
out; the rising branch of M/V = 0.5 m 3.6 to 7.1 % (a Must); D61's check on Tamai inside
(10.6 to 1.3 %), the two small bond checks inside, the transverse bond at the I-girder's
peak inside (49.8 to 0.0 %); 11 of 19 endings the same.

### The rule on unstable views (D54, D56): no rule, the rule as first written, the spike test

The spike test was carried out 2026-11-23 as a change to the measure (log 2026-11-23-03).
The three columns are the same run of r2c on the 29 cases, counted three ways; r2c's
differences from Response are the same in all three, and the same as in the run of record
before it (measured: the two runs' results set side by side). The generated figures are in
`docs/verification-results.md` ("View checks by tier", "Detail views where Response is
unstable"); the results page shows the same.

**Checks, tier by tier** (measured, `python tools/unstable.py VERIFY_OUT`). A check is one
view at one compared stage of one case; the last stage of a shear case is left out (D40).

| Tier | Checks | No rule: inside | outside | As first written (D54): inside | outside | unassessed | Spike test (D56): inside | outside | unassessed |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Must | 376 | 369 | 7 | 305 | 7 | 64 | 367 | 7 | 2 |
| Should | 808 | 764 | 44 | 598 | 17 | 193 | 763 | 44 | 1 |
| Could | 370 | 361 | 9 | 305 | 4 | 61 | 360 | 9 | 1 |

Of the 1,554 checks, 1,216 were tested. The other 338 have no stage on both sides (the
last stage of a case without shear, and the case with no load) or, twice, a view whose
lines could not be blended; they stay assessed, as the rule says.

**Cases, tier by tier** (measured, `python tools/targets.py VERIFY_OUT --counts`, with
`--before-d54` and `--d54-first`).

| Tier | No rule | As first written | Spike test |
|---|---:|---:|---:|
| Must (views of the stress state, without shear) | 14 of 15 | 14 of 15 | 14 of 15. The miss is the column under N alone (C2) |
| Should | 21 of 29 | 24 of 29 | 21 of 29 |
| Could | 23 of 29 | 26 of 29 | 23 of 29 |

Peak, rising branch, shape and post-peak are not touched by the rule.

**Every check the spike test leaves unassessed** (4; Musts first, for the owner's review
as the rule asks). Measured, `python tools/unstable.py VERIFY_OUT --list`. Percentages
are of a chart's largest value.

| Tier | Case | Response's stage | View | Response's departure from the blend of its neighbours | Its two neighbours apart | r2c's difference from Response |
|---|---|---|---|---:|---:|---:|
| Must | Column, N₀ = −4000 kN then M (`column-n4000-m`) | 28 (cracking) | principal tensile stress | 5.0 % | 4.1 % | 0.4 % |
| Must | Newbeam, N₀ = −2000 kN then M (`newbeam-n2000-m`) | 37 (peak) | principal tensile stress | 6.3 % | 3.8 % | 0.1 % |
| Should | Newbeam, V₀ = 50 kN then M (`newbeam-v0-m`) | 61 (peak) | shear on the crack | 8.9 % | 1.4 % | 0.1 % |
| Could | Newbeam, M + V at M/V = 1 m (`newbeam-mv`) | 30 (peak) | longitudinal bond | 7.3 % | 3.7 % | 0.0 % |

All four were inside before any rule. All four sit close to the two thresholds (the first row's
5.0 % is 5.006 % against "more than 5 %"), so a small change
in a reading or in the target would move them in or out.

**The bond chart as a test of the rule: not caught.** The case is Newbeam at M/V = 1 m
with a prestrain on the stirrups (`newbeam-stirrupdep-mv`); the view is the bond stress
along the stirrups, whose largest value is at the stirrups' end. It is compared at
cracking (stage 9) and at the peak (stage 28).

| Compared stage | Chart's largest value at the stage before, at the stage, at the stage after (MPa) | Response's departure | Its neighbours apart | As first written | Spike test | r2c's difference |
|---|---|---:|---:|---|---|---:|
| 9 (cracking) | 0.003, 0.005, 18.6 | 9.9 % | 100 % | unassessed | **assessed** (a step) | 3.5 % (0.0002 MPa of 0.005) |
| 28 (peak) | 9.5, 20.9, 32.7 | 18.0 % | 71 % | unassessed | **assessed** (a step) | 2.7 % |

The chart along the whole response, from Response's full capture (measured,
`python tools/unstable.py --trace CAPTURE transverse_average_bond`; Response alone, every
stage, though only stages 9 and 28 are compared):

| Stages | Largest value of the chart, stage by stage (MPa) |
|---|---|
| 1 to 9 | nothing (cracking at 9) |
| 10 to 17 | 18.6, 18.6, **0.13**, 18.6, 18.6, 18.6, 18.6, 18.6 |
| 18 to 27 | 37.2, **1.4**, 37.3, 37.4, 19.0, 19.2, 37.9, 38.1, 38.5, 9.5 |
| 28 to 34 | 20.9 (peak), 32.7, 34.4, 16.7, 36.0, 36.2, 17.8 |
| 35 to 41 | 17.9, 18.0, 18.0, 17.7, 36.6, 36.7, 45.0 |

What this shows:

- **The chart flickers between levels (about 0, 19 and 37 MPa, and others near the
  peak); it does not spike and return.** Of its 41 stages that can be tested, the rule
  as first written would leave 19 unassessed. The spike test would leave one: stage 12,
  where the chart drops to 0.13 MPa between two stages at 18.6. At every other jump the
  stage after is at a different level from the stage before, which the test reads as a
  step: behaviour to clone.
- **At the peak it is a different chart at each of three stages running.** That is the
  situation D54 described ("matching it at one stage is luck"), and the spike test does
  not cover it.
- **A drop to nothing is seen less well than a rise.** Stage 19 drops from 37 to 1.4 MPa
  and back, and its departure measures 4.9 %, under the target, so it is not a spike by
  the test. The measure is the comparison's own: how far the points of the stage's chart
  lie from the other curve, as a share of the stage's largest value. Where the stage's
  chart is nearly empty, its points lie close to the foot of the other curve, and the
  peak it lacks is not counted. This is the measure every view check uses (r2c's points
  are not measured against Response's curve either); it is noted here, not changed.

**The readings.** The owner confirmed three (D55): the stage's place by distance along
the curve; the blend taken depth by depth; a line one neighbour draws blended with
nothing. The spike test adds one, the developer's, confirmed by the owner (D58): "agree with each other" is
measured as any two records are compared, each neighbour in turn as the reference and on
its own largest value, the larger of the two taken. What the other readings would move
under the spike test (measured, `python tools/unstable.py VERIFY_OUT --readings`):

| Choice | Reading in use | Other reading | What the other reading moves |
|---|---|---|---|
| The stage's place between its neighbours (D55, decided) | By distance along the curve | By control value alone | 3 checks (2 more unassessed, 1 assessed again); Must unassessed 3 |
| | | By load alone | 2 more unassessed; Must unassessed 4 |
| | | Half way | 2 more unassessed; Must unassessed 4 |
| A line that one neighbour draws and the other does not (D55, decided) | Blended with nothing | Left out of the blend | No check changes |
| What the neighbours' difference is a percentage of (D58, decided) | Each neighbour's own largest value, both ways | The largest value of the chart at the stage, as the departure is | No check changes |

**The spike test on the 37 cases** (measured, `python tools/unstable.py VERIFY_OUT
--list`; the tables above are the 29 cases as they stood when the test was made). Of
1,953 view checks 1,573 are tested and 6 are left unassessed: the four above and two on
the new cases, both checks r2c is inside on. No new Must is unassessed. No case's result
in any tier changes against no rule.

| Tier | Case | Response's stage | View | Response's departure | Its two neighbours apart | r2c's difference |
|---|---|---|---|---:|---:|---:|
| Should | Tension stiffening Collins-Mitchell 1987 (`newbeam-tstiff2-mv`) | 30 (peak) | shear stress | 6.8 % | 4.2 % | 0.1 % |
| Could | Tension stiffening Izumo (`newbeam-tstiff3-mv`) | 30 (peak) | longitudinal bond | 6.8 % | 1.8 % | 0.0 % |

By tier, inside, outside and unassessed under the spike test: Must 415, 7, 2 of 424;
Should 1,013, 49, 2 of 1,064; Could 454, 9, 2 of 465.

### Step A-3, part by part

| Part | What was done | Outcome |
|---|---|---|
| 1. Material models on Newbeam | Eight cases proposed; each captured three more times (D57); moved into the set in a commit of their own; verify and report rerun | **All eight repeat. Musts met on all eight as they stood; no kernel change.** Five Should checks outside on three of the six shear cases, none of them a rule (below; D61). All Could views inside |
| 2. Softening models on the I-girder | Three proposed with reasons (D62). All 18 parked ones captured three more times; none moved in | **16 of 18 repeat exactly; two do not** (below; D63). The three proposed all repeat |
| 3. Which known deviations recur | Table below | How a shear response ends, on four of six; the flat-peak views (D47), the limit line (D38) and the bond at the stirrups' end (D46), once each or twice. The stage Response does not put in (D48) is not on Newbeam; on the I-girder it turns out to be tied to Response's own non-repeatability |
| The parked cases, run once | The 48 that remain | **Nothing moved** against the run at the end of step A-2: the kernel is the same (Risks) |

### The eight new cases

| Case | Musts | Should | What is left |
|---|---|---|---|
| Base curve linear, M | met (peak 0.00 %, every stress-state view inside, ending 0.3 %) | met | Nothing |
| Base curve elasto-plastic, M | met (peak 0.00 %, ending 0.0 %) | met | Nothing |
| Tension stiffening Vecchio-Collins 1982, M + V | met (peak +0.07 %, rising branch 0.05 %) | met | How the response ends (a Won't) |
| Collins-Mitchell 1987, M + V | met (+0.04 %, 0.03 %) | met | How the response ends (a Won't) |
| Izumo, M + V | met (+0.01 %, 0.02 %) | met | Nothing: it ends as Response's does |
| Tamai, M + V | met (−0.02 %, 0.06 %) | **one check outside:** shear on the crack at the peak, 10.6 % | That check (D61); how the response ends |
| Elasto-plastic, M + V | met (+0.16 %, 0.09 %) | **one check outside:** transverse bond at the peak, 7.0 % | That check (D61); how the response ends |
| Tension stiffening factor 0.5, M + V | met (−0.14 %, 0.18 %) | **three checks outside:** shear on the crack at the peak, 106 %; transverse bond at the fall of load and at cracking, 5.2 and 6.7 % | Those checks (D61). It ends as Response's does |

**The five Should checks outside: none is a rule** (measured: r2c put into Response's own
state at each of those stages, `python tools/diagnose.py states RECORD --stages N
--views`; and the two charts side by side, `python tools/viewlines.py`).

| Case and stage | View | As r2c solves it | In Response's own state | What it is |
|---|---|---:|---:|---|
| Factor 0.5, peak | shear on the crack | 106 % | 0.03 % | The top of this curve is flat (193.1 to 193.5 kN over the last six stages) and the two programs stop at different stages on it; the top of the cracked zone is 6 mm lower in r2c's. The chart's values are small (0.15 MPa at most), and r2c's then fall just on the other side of the rule for drawing the limit line on the positive side (a fiftieth: 0.022 against Response's 0.014), which is the 106 %. D47 and D38 recurring |
| Factor 0.5, fall of load and cracking | transverse bond | 5.2, 6.7 % | 0.4, 0.2 % | The stirrups have barely started to work: the whole chart is 0.05 to 0.10 MPa, and the difference 0.003 to 0.009 MPa |
| Tamai, peak | shear on the crack | 10.6 % | 18.4 % | A flat top again (193.0 to 193.1 kN over seven stages). The limit line starts with a jump at the top of the cracked zone (0 to 3.4 MPa), and that zone ends one node (1 mm) lower in r2c's state. In Response's own state r2c differs at that one node alone: Response has it just cracked (a width of 0.004 mm), r2c just not. D47 recurring |
| Elasto-plastic, peak | transverse bond | 7.0 % | 0.6 % | At the bottom end of the stirrups (2.7 of 20 MPa), at the same curvature and a load 0.16 % apart. r2c's stage there has converged (profile error 0.9 % against the program's limit of 1 %). The bond at the stirrups' end is that sensitive to the state. D46's kind, in a converged stage |

Also checked, because the risk was on record: with another tension stiffening model or
factor r2c's crack spacing tables are still Response's charts (within 0.05 mm on the four
captures tried, `python tools/spacing.py`). The branch of those routines that was not
read is not taken on these cases.

### The softening models on the I-girder (part 2)

**Proposed: three of the 18 parked cases** (D62; the reasons are there). None was moved in.

| Proposed | Model | The kind it stands for | Where it stands today (parked run, not of record) |
|---|---|---|---|
| `igirder-csoft2-m2v` | Vecchio-Collins 1986 | Strength lowered by the tensile strain alone; the strain at peak stress kept. The commonest kind: nine of the models, the default among them | peak −0.6 %, rising branch 2.0 %, **shape outside** |
| `igirder-csoft14-m2v` | Hsu-Zhang 1998 | Strength and the strain at peak stress both lowered, by a square-root rule, with a cap for high strength concrete that acts on this 60 MPa girder. The Hsu family (three models) | peak −0.8 %, **rising branch 6.9 %, shape outside** |
| `igirder-csoft3-m2v` | Vecchio-Collins 1992-A | Lowered by the ratio of tensile to compressive strain, with a curve of its own (a plateau). The ratio kind (three models) | peak −3.0 %, rising branch 3.7 %, shape the same: inside |

**How the 18 repeat** (measured, `python tools/repeat.py`: the capture the fixture was cut
from and three new ones, every stage and view byte for byte).

- **16 repeat exactly**, the three proposed among them, and softening 9 at M/V = 1 m.
- **Collins 1978 at M/V = 1 m (`igirder-csoft11-mv`) does not:** 22 stages in the capture
  of the fixture, 32 in all three new ones. The 32 are the 22 with ten more stages
  between a shear of 366 and 463 kN: the same ten, at the same loads, as on the I-girder
  with shear of the set (D57: 15 or 25 stages).
- **Zhu-Hsu-Lee 2001 at M/V = 2 m (`igirder-csoft16-m2v`, a model r2c refuses, D18) does
  not:** 62 stages three times, 61 once. The stage missing is one of those put in where
  the top cracks close (a moment of 37 kNm, between 53 and 38).

**What the difference is** (measured on the captures; that it is one cause is inferred).
Those ten stages are Response closing in on the web cracking: each a fifth of the way
from the last to the stage at 463 kN, which is the rule r2c has from the program. In its
short variant Response goes there in one step. **r2c has exactly the ten** (385.2 to
451.1 kN against Response's 385.3 to 450.7), and on softening 9, which repeats, exactly
the six Response has there. So at the web cracking r2c does what Response does in most
runs, and Response's short variant is Response not repeating itself. The stage missing on
softening 16 is the same thing at the other event, the closing of the top cracks, which
is where D48 is. D63.

### Which known deviations recur

The owner asked for this (D41): a deviation that recurs is likely Response's solver; one
that does not was a quirk of one case.

| Known deviation | On the seven shape cases (step A-1) | On the five reinforcement cases (step A-2) | On the eight material cases (step A-3) |
|---|---|---|---|
| How a shear response ends (a Won't, D1) | Recurs on both shear cases | Recurs on all three shear cases | **Recurs on four of the six shear cases.** With Vecchio-Collins 1982 and Collins-Mitchell 1987 both end falling, Response's on a stage far down (19, 23 % of the peak), r2c's just under its peak (92, 94 %). With Tamai and elasto-plastic Response's ends falling (25, 97 %) and r2c's stands still. With Izumo and with the factor 0.5 both stand still at the same place: the same ending |
| The shear profile iteration: views on a flat peak (D47) | The column with shear | Does not recur | **Recurs on two:** shear on the crack at the peak with the factor 0.5 and with Tamai. Both curves are flat at the top within 0.2 % over six or seven stages. One check each, where the column had ten |
| The shear profile iteration: a stage Response does not put in (D48) | The I-girder with shear | Not tested | **Not on Newbeam** (no new case has an event Response steps over). On the parked I-girders it is seen again at M/V = 1 m, and now with a cause in sight: Response itself keeps or drops such stages from run to run (D63) |
| D32: a fall of load just under the 2 % the measure counts from (V alone) | Does not recur | Not tested | Not tested: no new case is under V alone. The factor 0.5 has a fall of load before cracking, 3.6 % of the peak in Response and 3.5 % in r2c, well clear of the 2 % |
| D35, D36, C2 | D35 does not recur; D36 not tested; C2 is that case | D35 does not recur; D36 and C2 not tested | D35 does not recur (both base curves are inside at their last stage, 0.3 and 0.0 %); D36 and C2 not tested |
| D38: a limit line of shear on the crack that one program draws and the other does not | Does not recur | Does not recur | **Recurs once:** the factor 0.5 at its peak, as a consequence of the flat peak (above) |
| D39: the stirrups' memory of yielding (off) | Does not recur | No miss points to it | No miss points to it; not measured switched on |
| D46: a spike of transverse bond at the end of the stirrups | The I-girder with shear, in a stage not converged | Does not recur | **Recurs once, smaller:** elasto-plastic at its peak, 7.0 %, in a stage that has converged |
| D49: views at the peak of M/V = 0.5 m | (came with D49) | Does not recur | Does not recur |

What the pattern says (the developer's reading): the deviations that recur on the new
cases are all of one family, the state a shear case is in at or after a flat peak. None
is a material rule: in Response's own states every new case agrees. The models
themselves (base curves, tension stiffening, the factor) are Response's.

Every rule taken over is in `docs/kernel.md` with its source.

Known deviations are in `docs/status.md`: how shear responses end (a Won't, D1), the
circular column under axial load alone, which is not cloned (D12), the fall of load
before the peak under V alone (D32, with the stage compared across cracking since D49),
tension's shape (D36), the views at the peak of M/V = 0.5 m (D49), what is left of the
checks that came with the longitudinal crack spacing table (D46), and the shear profile
iteration (D50), with three effects: the views of the column with shear at its peak
(D47), the shape of the I-girder with shear (D43, D48) and the parked I-girders with
shear that end early. Since step A-4 that item has a measured description and a name,
"tries at states that do not settle" (`docs/status.md`; D66).

### What was removed (D18)

Each item of the scope inventory is now marked as documented or not, with the manual's page
(`docs/scope.md`). Removed, and now refused as out of scope: draped tendons (D4); the Hsu
softening models combined with Tamai tension stiffening (D5); compression softening 4 (D10),
16 and 17 (later than the manual); a segmental stress-strain curve for reinforcing steel. A
shape with no outline is an input error (D6). Response's program folder was never read, and
is not (D9). Three things were unclear and were put to the owner: the eleven softening models the manual names are kept (D21); 1.9.7's defaults are followed (D22); several sections in one file and the horizontal tie are refused (D23, done 2026-11-22).

## Decisions

Numbered once and never renumbered. The developer adds a question here, with a suggested
answer, instead of leaving it only in a session log; a log refers to it by number. The owner
answers here (or in conversation, and the developer records it here with the date).

**Status:** *decided* (owner, with date) · *suggested* (the developer's answer, awaiting the
owner) · *open* (no suggestion yet).

### Steering

| # | Question | Status | Answer |
|---|---|---|---|
| D1 | What "finished" means for Phase A | decided, owner 2026-11-22 | *Must:* peak, rising branch and shape inside on every case. *Should:* the endings of moment (and axial) responses inside on every case. *Won't:* shear endings; recorded as known deviations. |
| D1a | Reading of D1: "shape" for a shear case leaves out how the response ends, since the ending is a Won't | decided, owner 2026-11-22 (suggestion approved) | Yes |
| D2 | Detail views and post-peak: chase them? | decided, owner 2026-11-22 | *Must:* views of the stress state under moment and axial load. *Should:* views related to shear. *Could:* views related to cracking. |
| D3 | Shear endings: chase further or accept? | decided, owner 2026-11-22 | Accept: see D1 (Won't). |
| D20 | `docs/acceptance.md` still says "where r2c and Response differ, Response is right", with no qualifier | decided, owner 2026-11-22 (suggestion approved) | Reworded: "Response as documented is right; undocumented solver behaviour is not cloned"; the tiers of D1 and D2 added as the phase A exit criteria. Done 2026-11-22. The first half is superseded by D34. |

### Scope

| # | Question | Status | Answer |
|---|---|---|---|
| D4 | Draped tendons (rule not found; effect under 0.1 %) | decided, owner 2026-11-22 | Out of scope |
| D5 | Hsu softening models with Tamai tension stiffening | decided, owner 2026-11-22 (suggestion approved) | Out: a research feature, not the calculator |
| D6 | A shape with no outline (Response cannot solve it; r2c builds it) | decided, owner 2026-11-22 (suggestion approved) | Reject it, as Response does |
| D7 | Inputs Response rejects are input errors in r2c | decided, owner 2026-11-22 (suggestion approved) | Confirm |
| D8 | Two added scope statuses, "no effect" and "not solvable" | decided, owner 2026-11-22 (suggestion approved) | Confirm |
| D9 | Response's program folder (`rebar.dat`, `r2k.r2k`): should r2c read it? | decided, owner 2026-11-22 (suggestion approved) | No: outside the calculator |
| D10 | Compression softening 4 ("Unsupported Method") | decided, owner 2026-11-22 (suggestion approved) | Out: undocumented |
| D11 | Interlocking hoops analysed as stirrups (inferred, within 0.8 %) | decided, owner 2026-11-22 (suggestion approved) | Confirm |
| D12 | Circular column under axial load alone after its peak (C2) | decided, owner 2026-11-22 | Looks wrong in Response: not cloned; r2c's uniform post-peak stands. Pure N stays in Phase A on Newbeam. |
| D17 | Which document defines a complete feature | decided, owner 2026-11-22 (suggestion approved); amended by D34 | The manual (thesis Appendix A) for which features exist; ~~the thesis~~ the binary for how they calculate (D34) |
| D18 | Features built beyond the documented set (less common softening models, segmental steel, …) | decided, owner 2026-11-22 | Remove the code |
| D21 | Compression softening models that the manual names but that neither the manual nor the thesis gives a rule for (eleven of them: Vecchio-Collins 1982, 1992-A and 1992-B, Mehlhorn, Maekawa, Noguchi, Belarbi-Hsu, Collins 1978, Kaufmann-Marti, Hsu-Zhang 1998, Hsu 1993). Their rules in r2c were read from the binary. D18 names "less common softening models" for removal; the manual lists them, so they were kept | decided, owner 2026-11-22 | **Keep them.** Being named in the manual counts as documented; their rules from the binary stay. (The developer had suggested removing them.) |
| D22 | The default compression softening of Response 1.9.7 (Collins-Bentz 2011) is later than the manual and the thesis, so by D17 it is not documented. Every case uses it. For Newbeam's concrete it is the thesis' own equation; they differ above 57 MPa. The automatic tensile strength is another default where the program differs from the thesis | decided, owner 2026-11-22 (suggestion approved) | Keep. Where a default of Response 1.9.7 differs from the 2000 documents, r2c follows the program, because the oracle runs with its defaults |
| D23 | Two things an input file can carry that the manual does not have, and that r2c reads as the nearest documented thing with no code of their own: several sections in one file (the first is read), and the horizontal tie (read as a stirrup). Both occur only in Response's sample inputs, which are parked | decided, owner 2026-11-22 | **Refuse them now**, with a reason, as for the other removals (D24). (The developer had suggested leaving them until phase B.) **Done 2026-11-22:** the six parked cases on Response's sample files that hold several sections are refused and kept |
| D24 | Reading of "out of scope" and "remove" (D4, D5, D10, D18): r2c refuses such an input and says why, where before it read a drape and ignored it, or ran a Hsu model with Tamai tension stiffening as two independent models | decided, owner 2026-11-22 (reading confirmed) | Yes: refuse, do not ignore silently |

### Measurement and test set (meta-development)

| # | Question | Status | Answer |
|---|---|---|---|
| D13 | Stage matching: a 0.5 % change in r2c's load can switch the matched stage and flip 11 view checks | decided, owner 2026-11-22 (suggestion approved) | Fix the measure before any work on views. **Done 2026-11-22:** a stage is matched between the same features of the two curves. Without shear only the no-load case's first stage was re-matched, and no check changed; with shear ten stages, mostly after the peak, are now matched to like states (one had been matched to r2c's stage 1) |
| D14 | F1: Response's cracking-under-compression rule inside the node | decided, owner 2026-11-22 (suggestion approved) | Yes, after D13. **Done 2026-11-22** (A2 part 2) |
| D15 | The generated results JSON is committed on every run (~80,000 lines) | decided, owner 2026-11-22 (suggestion approved) | Build it in CI instead of storing it |
| D16 | The test set has grown to 85 cases | decided, owner 2026-11-22 | Develop on Newbeam; the rest is parked until Phase B. Amended by D41: the set widens step by step within phase A |
| D19 | Parked fixtures: delete, or keep and not run by default? | decided, owner 2026-11-22 (suggestion approved) | Keep them, not run by default |
| D25 | The shape check still counts how a shear response ends, against D1a. Two cases (M/V = 0.5 m and 2 m) are outside on shape for that reason alone | decided, owner 2026-11-22 (reading confirmed) | Change the measure so that shape leaves out the ending for shear cases. **Done 2026-11-22:** shape 13 → 15 of 17 |
| D27 | Which of the 21 detail views are Must, Should or Could | decided, owner 2026-11-22 | Must: the stress-state views on cases without shear, including steel stress at a crack and the principal tensile strain and stress (the owner's choice). Should: shear views, and stress-state views on shear cases. Could: cracking views. Lists in `docs/acceptance.md` |
| D28 | Bounds, in case a Must is harder than it looks | decided, owner 2026-11-22 | Two grounded approaches per part at most, no tuning to fit, no regression; on stopping, put it to the owner with options. In `docs/acceptance.md` |

### Left by increment A2 (answered 2026-11-22)

| # | Question | Status | Answer |
|---|---|---|---|
| D29 | Reading of the no-regression bound (D28: "no Must view that is inside may go outside"). With Response's layering, principal tensile stress on M went from 18.2 to 0.0 % at the peak and from 4.2 to 7.2 % at the last stage. The developer read the bound view by view on a case, as the report counts it: that view on M was outside before and is outside now, so the layering was kept. Stage by stage it is a regression | decided, owner 2026-11-22 | **Confirmed: the binary's layering stays.** Under D34 the stage left on M (7.2 %) is not a known deviation; it is work in increment A3. (The developer had suggested: Confirm, and accept that stage as a known deviation. At that stage r2c has Response's points, and gives Response's forces in Response's own state; the two states differ by 0.005 mm/m of strain, less than Response's own solve leaves unbalanced, and next to a crack front that is 7 % of the chart. Other options: take the layering out again (the four stages that came inside go back out), or measure this view differently at a crack front (meta-development, with the owner)) |
| D30 | Where no bar crosses the cracked zone (under N + M the zone is below the bottom bars), the thesis says the concrete tension is not reduced; Response 1.9.7 reduces it to the floor it keeps after cracking. r2c follows the thesis. This is the one principal-tension miss left that has a rule behind it: N + M at cracking, 51.5 % | decided by D34 (owner 2026-11-22) | **Follow the program** (D34: the binary is followed where it and the thesis differ), as for the defaults in D22: the oracle runs the program. Tried and not kept: 51.5 to 0.3 %, nothing else moves, the Must views go to 6 of 8. One line of code |
| D31 | Tension's shape (A2 part 4, stopped). Response's curve has one more rising point before the fall at cracking than r2c's (276.2 against 274.5 kN; r2c's own limit is about 275.6), and the measure reads the order of cracking and the fall from that point. Response's solve carries on with a state it has not balanced; r2c finds none there | decided, owner 2026-11-22 | **Clone it.** Under D34, cloning how Response's solve gives up at cracking under tension is allowed. It is work in increment A3, not a known deviation. (The developer had suggested: Accept as a known deviation. Other options: read cracking and a fall at the same step as one feature (a change to the measure, with the owner); or clone how Response's solve gives up (a third approach). Since D34 the stance no longer excludes this option: solver behaviour read from the binary is in) |
| D32 | V alone's shape (A2 part 5, no kernel change). r2c now has the fall of load before the peak, 1.9 % of the peak deep; Response's is 2.2 % and the measure counts a fall from 2 % | decided, owner 2026-11-22 | **Accept as a known deviation for now. No change to the measure.** (The developer had suggested: Accept as a known deviation, or count a fall in r2c's curve where Response has one at the same place and r2c's is within the 5 % target of it (a change to the measure, with the owner). No third approach is proposed: every check at that stage is inside target) |
| D33 | What comes after A2. With D29 to D32 answered as suggested and D30 carried out, the Musts left are −M's two views at its last stage, which follow from how −M ends (a Should, 20 %) | decided, owner 2026-11-22 | **Approved, extended: increment A3**, in this order: D30; the ending of −M with its two Must views; principal tensile stress on M at its last stage (D29); tension's shape (D31); if time allows, the views related to shear. The bounds of D28 apply to each part; an approach that reads the rule from the binary counts as one approach. The parked cases are run once before the end. (The developer had suggested: Next increment: the ending of −M, then the views related to shear (Should). Before phase B, look at the parked cases the changes of A2 moved (Risks)) |


### Left by increment A3 (new, 2026-11-22)

| # | Question | Status | Answer |
|---|---|---|---|
| D35 | M's last stage (A3 part 3). Response stops a stage's solve once the unbalanced force is within 0.1 % of the loads; r2c goes on to the balanced state. Next to a crack front that difference (0.005 mm/m of strain) is the 7.2 %. With Response's solve switched on, M comes inside (0.4 %) and r2c's last states sit 5 to 20 times closer to Response's; but which side of a crack front a point falls on is then decided by 0.005 mm/m in the other direction on "constant N +200 kN, then M", whose last stage goes from 1.1 to 6.2 %. Seven of eight cases are inside either way; the no-regression bound says the solve stays off | decided, owner 2026-11-22 (suggestion approved) | **Switch Response's solve on**, and accept the last-stage point on "constant N +200 kN, then M" as a known deviation |
| D36 | Tension's shape (A3 part 4). Under a stepped axial strain Response uses another solve: half steps and a wide tolerance, so its states before cracking are 40 to 130 N m out of balance, and that is why it finds one more rising point. With that solve switched on r2c has the point and the shape is inside, but at the peak of tension and of N + M two Must views go outside. In that solve the stiffness it steps on, and the step when moment grows with axial load, are still r2c's own | decided, owner 2026-11-22 | **Leave it off and accept tension's shape as a known deviation** for phase A: matching it is tightening, not scope. The half-built solve stays off; revisit in phase B. (The developer had suggested finishing the solve first.) |
| D37 | What comes next. A3 part 5 (the views related to shear) was not started. One parked case, the I-girder with strands under M, lost its ending to the rupture rule of A3 part 2 (Risks) | decided, owner 2026-11-22 | **Increment A4: the views related to shear first** (the last scope in phase A), with D35 carried out. D36's third step is not in A4. The I-girder's ending waits for phase B. (The developer had suggested D36's third step first.) |

### Left by increment A4 (new, 2026-11-22)

| # | Question | Status | Answer |
|---|---|---|---|
| D38 | Shear on crack: a line that one program draws and the other does not. Response draws the limit of the shear on a crack only once the largest value on the chart passes 0.001 MPa, and on the negative side only when the negative values are over a fiftieth of the positive. r2c now follows that rule. At two stages the values are so small (0.0015 against 0.0002 MPa; a ratio of exactly a fiftieth at the printed precision) that the two programs fall on either side of the rule, and the measure counts a line that is missing as a difference of 100 % | decided, owner 2026-11-22 (suggestion approved) | **Accept as known deviations** (two stages: M/V = 2 m at cracking, "M constant, then M + V" at its first fall) |
| D39 | How the stirrups remember yielding (A4 part 2c). Response keeps the stirrups' plastic strain at each stage's own points over the depth; r2c keeps it on a fixed grid about 6 mm apart, which is too coarse next to a crack front. With Response's rule switched on, the peak of "N constant, then M + V" comes inside (shear stress 15.5 to 1.3 %) and so do four checks on M/V = 0.5 m, but the rising branch of M/V = 0.5 m, a Must, goes outside (3.7 to 7.6 %): that case has a fall of load and a recovery on the way up, and where r2c takes the fall moves. The no-regression bound says it stays off | decided, owner 2026-11-22 (suggestion approved) | **Leave it off for now**; see whether the same miss appears on the other shapes before taking it up again |
| D40 | Views at the last stage of a shear response. How a shear response ends is a Won't (D1), and the shape check leaves the ending out for shear cases (D25). The views are still compared at the last stage, where the two programs are in different states (often Response's last stage is one it has not converged). Eight of the nine shear cases are outside on their views there, two of them for that alone; so the Should on shear views cannot be met in phase A as it is measured | decided, owner 2026-11-22 (suggestion approved) | **Leave the last stage out of the view checks for shear cases** (a change to the measure, the counterpart of D25), and report the last-stage views separately |
| D41 | What comes next. After A4 every Must miss is a known deviation by the owner's decision, and the Should without shear is met | decided, owner 2026-11-22 | **Neither more Newbeam nor phase B yet: widen the development set step by step**, one variable at a time, so the kernel is not fitted to Newbeam. Step A-1 is shape: the seven Quick Define cases. Each new case meets the same tiers (or its misses become known deviations by the owner's decision); the cases already in the set are held by the no-regression bound. Phase B becomes the review of the test set and targets at the end. Known deviations are watched as the set grows: one that recurs on other shapes is likely Response's solver; one that does not was a Newbeam quirk. (The developer had suggested calling phase A done on its Musts and starting phase B.) |

### Left by step A-1 (new, 2026-11-22)

| # | Question | Status | Answer |
|---|---|---|---|
| D40a | Reading of D40. Where a shear response ends at its peak, the last stage is the peak. The developer kept that stage in the view checks, as the peak; only a last stage after the peak is left out. (No case in the set ends at its peak in Response today.) | decided, owner 2026-11-22 (reading confirmed) | Yes: a last stage that is also the peak stays assessed |
| D42 | The column with shear is outside on its views at cracking for a reason that is not in the kernel. The two curves agree within 0.4 % up to the peak, stage for stage. The measure reads "cracking" as the first step whose stiffness is under 0.4 of the first; Response's load at one stage is 70.5 kN and r2c's 71.0, and that puts "cracking" at stage 15 of one curve and stage 11 of the other. Since D13 a feature stage is compared with the other curve's stage at the same feature, so the views of stage 15 are compared with those of stage 11: 15 Must and Should views outside, up to 100 %. Compared with r2c's stage 15, none is outside. The same happens at the peak, on a flat top: the largest loads are two stages apart | decided, owner 2026-11-22 (suggestion approved) | **Change the measure:** where the two curves have a stage at the same place (within the target, in load and control value together), compare those; use the feature only where they do not. First part of step A-1b. **Done 2026-11-22**, with D13's purpose kept explicitly: never across a fall of load |
| D43 | **The shape of the I-girder with shear, a Must.** This girder is cambered by its strands and its top is cracked under no load. As the load comes on the top cracks close, at a shear of about 34 kN in Response. Response's curve goes straight from 30.9 to 34.5 kN there. r2c sees the cracks closing as an event between two stages, as Response's rule says, and puts two more stages in between; they are states with the top still cracked, at 49.5 and 51.1 kN, and from them the load falls back to 34.4: a fall of 2.5 % of the peak, where the measure counts from 2 %. Before and after it the two curves agree (rising branch 2.4 %, peak +0.05 %). Why Response puts no stage there was not found: the helper that was reading it was stopped part-way. Its two trial rules (how the program tests "cracked" between stages; a stage put in between that fails is dropped) were not verified, did not remove the fall, and are not in the code | decided, owner 2026-11-22 (suggestion approved) | **Accept as a known deviation for now, and finish the reading** of Response's stage control in step A-1b. **Read 2026-11-22, not resolved:** D48 |
| D44 | Which of the seven have joined the set (`docs/acceptance.md`: a case joins when it meets the criteria or its misses are accepted by the owner) | decided, owner 2026-11-22 | **All seven join the set**, with D42 and D43 as answered |
| D45 | What comes next. Two things were started in step A-1 and not finished: the I-girder with shear's shape (D43), and how Response builds its crack spacing over the depth on other shapes: bars around a circle and hoops (21 and 11 % off on the column), the ends of a stirrup (6 to 8 % on the T-beam), a step in width. The spacing is a Could, but the shear on the crack follows it, and that is the one shear view still outside on the column and the I-girder in Response's own states | decided, owner 2026-11-22 (suggestion approved, reordered) | **Step A-1b before the next variable:** D42's measure change first (it changes what the results page shows), then D43's reading, then the crack spacing from the program. **Done 2026-11-22**; left by it: D46, D47, D48 |

### Left by step A-1b (new, 2026-11-22)

| # | Question | Status | Answer |
|---|---|---|---|
| D46 | **The longitudinal crack spacing table, read from the program, is switched off.** It reproduces Response's chart to 0.001 mm on every shape tried. Switched on, 43 checks come inside on the 24 cases (measured against the run of record): every longitudinal crack spacing check, crack widths and diagonal spacing with them, the Could views on 20 of 24 cases instead of 15, and the last-stage point of "constant N +200 kN, then M" (D35, a known deviation on a Must: 6.2 to 1.4 %; the Must views would stand at 12 of 13). In Response's own states the column with shear then agrees on every view but one. Seven checks go outside, and one of them is a Must: **the rising branch of M/V = 0.5 m, 2.7 to 9.9 %.** That figure is r2c's last stage. The response of that case ends differently in the two programs (a Won't), r2c's last stage now falls back further than before, and the point it falls to is nearest to Response's fall of load *before* its peak, so the measure counts it with the rising branch. Response's own rising points stay within 2.7 % of r2c's curve. The others that go outside: transverse bond at the peak of the I-girder with shear (2.5 to 49.8 %, which takes that case's Should views outside again) and of M/V = 2 m (3.7 to 22.5 %), both a spike at the end of the stirrups in a stage r2c has not converged (in Response's own state the I-girder's is 0.00 % off); two views of M/V = 0.5 m by a point; the post-peak of V alone (3.7 to 6.9 %). The no-regression bound says a rising branch may not go outside, so the table is off. (The same case was what kept D39 off.) | decided, owner 2026-11-22 | **Switch the longitudinal table on.** Accept the rising branch of M/V = 0.5 m as a known deviation: the point the measure counts is r2c's last stage, after its own peak, so it belongs to how the shear response ends (a Won't, D1). The other six checks that go outside are recorded with it; the transverse bond spikes are taken up in step A-1c if they come from the shear profile iteration. **Done 2026-11-22** (step A-1c): switched on, 43 in and 7 out as foreseen. The I-girder's spike goes with the program's own solve of a stage, which is off |
| D47 | The column with shear, views at its peak (a Should). Since D42 its views at cracking are inside. At the peak ten Must- and Should-tier views are 8 to 14 % off although curvature and load agree (417.8 against 417.2 kN): the top of this curve is flat within 0.2 % over three stages and the two programs sit in different states on it. Put into Response's own state at that stage, r2c agrees on every such view within 2 % but two: shear on the crack (6.4 %; 1.5 % with D46) and transverse bond (12.5 %, not explained; that rule was never checked on a hoop). This is the known deviation "a peak reached in a slightly different state" of three Newbeam shear cases, recurring | decided, owner 2026-11-22 | **Accept for now, but not as a separate deviation:** it is recorded as one of the effects of a single open item, the shear profile iteration (with D48 and the parked I-girders that end early), taken up in step A-1c. **Taken up 2026-11-22, unchanged:** D50 |
| D48 | **The shape of the I-girder with shear (D43) after the reading.** What is now known: at M/V = 2 m Response keeps the stages where the top cracks close (every parked case of this girder), and r2c has them exactly. At M/V = 1 m (this case and one parked one) Response has none of them, and also none where the web cracks later; a third parked case at M/V = 1 m does close in on the web. By every rule read, Response must have tried a stage in between at those places and had it fail; r2c solves the same stage without trouble, with the program's own solve written out as well as with its own. Two approaches were tried (the rules for a stage put in between; the program's solve), and the bound stops a third. What was not read is named in `docs/kernel.md` ("Open: the same girder at M/V = 1 m") | decided, owner 2026-11-22 | **Not on to reinforcement yet. Step A-1c: the shear profile iteration from the binary**, the part of the shear solve not yet set against the program and the likely common cause of D43/D48, D47 and the parked I-girders with shear that end early. The parked I-girders with shear are its diagnostic (not set members). Usual bounds: two approaches. If it does not break through, D47, D48 and the early ends are accepted together as one known deviation and reinforcement comes next. (The developer had suggested keeping D48 as a known deviation and going on to reinforcement.) **Done 2026-11-22, not resolved:** two approaches used; D49, D50 |

### Left by step A-1c (new, 2026-11-22)

| # | Question | Status | Answer |
|---|---|---|---|
| D49 | **Response's handling of the shear strain profile is written and switched off.** It is the program's own rule for updating the profile between the passes on a stage and for what one stage hands to the next. Switched on, on the 24 cases: the rising branch of M/V = 0.5 m comes back inside (9.9 to 3.6 %), so that Must stands at 24 of 24 again and the known deviation of D46 goes; post-peak 16 to 18 cases; Should views 14 to 16 cases. Against that, 22 checks go outside and 11 come inside, and the Could views go from 20 to 18 cases. Of the 22, nine are views at the peak of M/V = 0.5 m (up to 15.5 %, Should and Could). Eleven are one stage of V alone and are not a real difference: r2c's fall of load at cracking there becomes 1.2 % of the peak (1.9 % now, Response's 2.2 %, counted from 2 %: D32), and the measure then compares Response's stage after cracking with r2c's stage before cracking, which has the same load. No Must goes outside. On the parked I-girders with shear one fewer ends early. It was not switched on because the brief asked for a rule to be verified against Response's own stages first, and that check is neutral: r2c has about as many of Response's stages with it as without | decided, owner 2026-11-23 (suggestion approved) | **Switch it on.** The stage of V alone compared across cracking is accepted as part of D32's known deviation. The views at the peak of M/V = 0.5 m that go outside (Should and Could) are recorded as known deviations. The measure comparing stages across cracking is noted as a recurring pattern (D13, D25, D40, D42, D49), for a meta-development session with the owner later, not now. **Done 2026-11-23** (step A-2): 11 in and 22 out as foreseen |
| D50 | **What comes next.** The shear profile iteration did not break through in two approaches (above). What is left of it: the column with shear's views at its flat peak (D47), the shape of the I-girder with shear (D48), and the parked I-girders with shear that end early (3 of 16, or 2 with D49). What was not read is listed in `docs/status.md`. One lead was found and not followed, because the bound was reached: the I-girder is exactly 1 m deep, and M/V = 1 m is the one ratio at which Response drops the stage, so a comparison of M/V with the depth inside the program may fall the other way there by rounding | decided, owner 2026-11-23 | **Test the lead first, with the oracle, not the binary:** run the I-girder with shear through Response (r2x) at M/V = 0.99 m and 1.01 m. If Response keeps the stage at either, the M/V = 1 m case is rounding against the depth in the program: clone that, bounded to this one comparison. If not, drop the lead. **Either way, then record D47, D48 and the early ends as one known deviation, "the shear profile iteration", and go on to reinforcement (step A-2).** The two new captures are diagnostics, not set members. (The developer had suggested going on to reinforcement directly.) **Done 2026-11-23** (step A-2): no stage at either, lead dropped (D51 for the reading at 0.99 m); the one known deviation recorded; reinforcement done |

### Left by step A-2 (new, 2026-11-23)

| # | Question | Status | Answer |
|---|---|---|---|
| D51 | **Reading of D50's test, for the owner to confirm.** The owner's rule: "if Response keeps the stage at either [0.99 m or 1.01 m], … clone that; if not, drop the lead". At 1.01 m it is plain: Response's curve is that of 1 m. At 0.99 m Response's curve does have a point with the top still cracked (50.0 kN) and a fall of load after it, which r2c has too (49.9 kN). But that point is an ordinary stage of its step, which is half as long there because M/V is under the depth; r2c has that rule already. The stage in question in D48 is one put in *between* stages while closing in on the cracks closing, and Response has none of those at 0.99 m either (r2c has one, at 51.8 kN). The developer read this as "does not keep the stage" and dropped the lead | decided, owner 2026-11-23 (reading confirmed) | Confirmed: not rounding against the depth; the lead is dropped |
| D52 | **The set for reinforcement is five cases; the brief asked for about six to eight.** Only five parked fixtures vary the reinforcement and can be run. Two more vary it and are refused by earlier decisions: the segmental steel curve (D18) and draped tendons (D4). Reinforcement inputs that no fixture covers: stirrups given as a single leg, open or closed (Newbeam's are T-headed single legs; the column's hoops); two stirrup types in one section (Response keeps no stirrup history then, and the bond rule is not checked for it); stirrups over part of the depth; a bar spacing given on a layer; bars marked as a distributed pattern; a prestrain on bars under shear. Adding cases is a change to the test set, so it is the owner's | decided, owner 2026-11-23 (suggestion approved) | Five is enough; no new captures for reinforcement |
| D53 | **What comes next.** Steps A-1 and A-2 are worked through; every Must miss on the 29 cases is a known deviation or the owner's override. The next variable in D41's order is material models. Parked there: the tension stiffening models and factor on Newbeam with shear (6 cases), two concrete base curves on Newbeam under M (2), given crack spacings (1), and the compression softening models on the I-girder with shear (16 that run). The I-girder ones bring the shear profile iteration with them: on today's kernel 1 of the 16 ends early and 11 are outside on a Must | decided, owner 2026-11-23 (suggestion approved) | **Material models next (step A-3):** the Newbeam cases first, then the softening models on the I-girder. Before it, D54 is carried out |

### Left by step A-3 (new, 2026-11-23)

| # | Question | Status | Answer |
|---|---|---|---|
| D60 | **Reading of the brief, for the owner to confirm: the given crack spacings are not a material model.** D53 counted the case with crack spacings given (`newbeam-smx-mv`) among the material models. In Response it is a setting of the whole section (beside the moment axis), not of a concrete, and the brief for this step names concrete models, tension stiffening and its factor. The developer left it parked. It is inside on peak, rising branch and shape today (peak +0.07 %) | decided, owner 2026-11-24 (reading confirmed) | Confirmed: the given crack spacings are a setting of the section; taken with the settings of the section and units |
| D61 | **Five Should checks outside on three of the new shear cases: accept as known deviations?** (table "The five Should checks outside"). Shear on the crack at the peak with the tension stiffening factor 0.5 (106 %) and with Tamai (10.6 %); transverse bond at the peak with elasto-plastic tension stiffening (7.0 %) and, on a chart of 0.1 MPa, at the fall of load and at cracking with the factor 0.5 (5.2, 6.7 %). In Response's own state at each of those stages r2c agrees within 3 % on every one of these views, but for one node at the top of the cracked zone with Tamai. So no rule is behind them and there was nothing to read from the program: they are the state at a flat peak (D47), the limit line that follows from it (D38), and the bond at the stirrups' end (D46). The Musts are met on all eight | decided, owner 2026-11-24 (suggestion approved) | **Accept as known deviations for now, and the eight stand in the set.** They are effects of the open item taken up next (D64); each is checked again at the end of it |
| D62 | **Which softening cases on the I-girder join the set** (the owner asked for two or three that cover the kinds of model, not all 18). The 15 models r2c has besides the default fall into kinds by what the rule does (`docs/kernel.md`, "Compression softening"): (1) strength lowered by the tensile strain alone, the strain at peak stress kept (nine models, the default among them); (2) lowered by the ratio of tensile to compressive strain (Vecchio-Collins 1982 and 1992-A; Collins 1978 uses their sum); (3) the Hsu family, strength and peak strain both lowered by a square-root rule (three); and "none". All but two are at M/V = 2 m | decided, owner 2026-11-24 (suggestion approved) | **The three: `igirder-csoft2-m2v`, `igirder-csoft14-m2v`, `igirder-csoft3-m2v`.** In step A-4 they are diagnostics of the flat peak (D64), not set members; they join at its end, with the owner's agreement on any Must miss left |
| D63 | **Response's non-repeatability is in the stages it puts in while closing in on an event, and r2c has the stages of its longer variant. What follows for D48 and for the fixtures?** Measured (above, and `docs/status.md`): on the I-girder at M/V = 1 m Response closes in on the web cracking with ten stages in most runs (3 of 5 on the case in the set, 3 of 4 on Collins 1978) and with none in the others; r2c has exactly the ten. Softening 9 at M/V = 1 m repeats, with six such stages, and r2c has exactly the six. Softening 16 at M/V = 2 m lost one such stage in one run of four, at the closing of the top cracks. D48 is the same thing seen from the other side: at the closing of the top cracks at M/V = 1 m Response has no stage put in, in every capture so far (13 captures of three cases), where the rules as read say it should, and r2c has them. So the dropping of a stage put in between is something Response does not do the same way twice. Inferred, not read: the program takes such a stage from something that is not set by the input alone (memory left by an earlier stage or try, for one) | decided, owner 2026-11-24 (suggestion approved) | **(a) Leave the fixtures as they are; (b) record D48's stage as "Response does not repeat itself here", still a known deviation.** (c) is not taken up on its own, but what a stage starts from is one of the leads of D64 |

### Where Response is unstable (2026-11-23, after A2)

| # | Question | Status | Answer |
|---|---|---|---|
| D54 | Matching the shear views needs a very tight clone, and some of Response's own views jump between neighbouring stages (the bond chart at the end of prestrained stirrups: 0.1 to 38 MPa from stage to stage, step A-2). Matching such a view at one stage is luck; the stage-by-stage measure makes it worse near cracking, the peak and the ending (D13, D25, D40, D42, D49) | decided, owner 2026-11-23 | **A view check where Response itself is unstable is reported, not assessed.** Unstable: Response's view at the stage lies farther than the views target from the blend of its neighbouring stages' views. Checks in steady stretches stay strict; the curves are not affected; every Must left unassessed is listed for the owner. The rule is in `docs/acceptance.md`, "Where Response is unstable". Carried out by the developer as a measure change before step A-3: views captured at the neighbouring stages, the test in the measure, the report showing Response's departure beside r2c's. **Done 2026-11-23** (log 2026-11-23-02): "The rule on unstable views" above; D55 and D56 came out of it |
| D55 | **Three readings of the rule's wording, for the owner to confirm.** (a) "At that stage's place along the control curve": the developer took the place by distance along the curve (load scaled by Response's peak, control value by its largest value, as the curves are measured), because it works on every branch, at a peak and across a fall of load, where load alone or control value alone turn back. (b) Response layers the section afresh at each stage, so the points of a view differ between neighbours: the blend is taken depth by depth. (c) A line that one neighbour draws and the other does not is blended with nothing. What each moves is in the table of readings above: (a) 48 to 78 of 1,554 checks with the other readings, none of them a Must miss; (c) nothing; (b) has no other reading that can be measured | decided, owner 2026-11-23 (readings confirmed) | **Confirm all three:** place by distance along the curve; blend depth by depth; a line one neighbour draws blended with nothing |
| D57 | **Response gives two different responses for the I-girder with shear (M/V = 1 m), run to run.** Same input, same loads, same program: 15 stages (the fixture, captured 2026-11-21, and one run of four on 2026-11-23) or 25 stages (three runs of four). The 25 hold the 15 with every view identical, and ten more stages between a shear of 366 and 463 kN, where the curve is the same straight rise. Peak, rising branch, post-peak, shape and every compared view of r2c come out the same against either. The other 28 cases repeated exactly. It is not the stage of D48 (that one is at 34 kN). Why Response does this was not looked into | decided, owner 2026-11-23 | **Keep the 15-stage fixture and note the case as not repeatable. From now on each new case is captured three times when the set is widened,** and any that does not repeat is noted before it joins; the direct evidence of Response's instability. Start with the cases of step A-3 |
| D56 | **The rule reaches further than its example: is that what was meant?** Views are compared at cracking, falls of load and the peak, which is where Response's views change most between stages; a steady stretch is not compared at all. So the rule leaves one check in five unassessed (318 of 1,554), nine in ten of them checks r2c was inside on. All 64 unassessed Musts were inside, r2c within 1.7 % of Response. It also takes 32 misses out of the count, among them known deviations (by case and stage: D47, and part of D32, D46 and D49). No Must miss is hidden by it. Whether a stage where Response jumps is one where a match "is luck" is a structural judgement and the owner's: r2c matches most of these jumps closely, which may not be luck | decided, owner 2026-11-23 | **No: the rule reached too far. Narrow it to spikes.** A check is unassessed only where Response's two neighbouring views agree with each other (within the views target) and its view at the stage departs from their blend by more than the target. A step, such as cracking, stays assessed: r2c follows most of them closely, which is behaviour to clone, not luck, and leaving them out would hide a regression at the stages that matter most. Wording in `docs/acceptance.md`. Carried out as a measure change before step A-3 (the neighbour captures are already in the fixtures). (The developer had suggested keeping the rule as written for step A-3.). **Done 2026-11-23** (log 2026-11-23-03): the spike test leaves 4 checks unassessed where the first rule left 318, and does not catch the bond chart; D58 and D59 came out of it |
| D58 | **One reading of the spike test's wording, for the owner to confirm.** "Its two neighbours agree with each other, within the views target": the comparison measures one chart's points against another's curve, as a share of the first chart's largest value, and here neither neighbour is the reference. The developer measured it both ways, each neighbour on its own largest value, and took the larger. The other reading puts both neighbours on the scale of the chart at the stage, as the departure is. On the 29 cases the two give the same four checks | decided, owner 2026-11-23 (reading confirmed) | Confirmed: both ways, each neighbour on its own largest value |
| D59 | **The spike test does not catch the bond chart at the end of the prestrained stirrups, the example D54 was written for. Is that acceptable?** (structural) At the peak Response's chart is 9.5, 20.9 and 32.7 MPa at three stages running; along the whole response it changes level at about half its stages and comes straight back only once. By the test these are steps, and the check stays assessed. r2c is 2.7 % from Response at the peak today, so nothing is outside because of it; but D54's point stands for this view, that a match at one stage is not promised at another. More widely the spike test leaves 4 checks of 1,554 unassessed, all marginal, so as carried out it has almost no effect: the tiers stand as they did with no rule ("The rule on unstable views" above) | decided, owner 2026-11-23 (suggestion approved) | **Leave the spike test as it is, and keep the bond chart at the end of the prestrained stirrups on record as a view where agreement is not promised.** It is inside today (2.7 % at the peak). If it goes outside, the owner may exempt it by name (option a) rather than build a test around one chart. The spike test is kept: it is built, and it can only leave out a real spike. What the result shows: Response is steady almost everywhere, so the sensitivity of the shear views is mostly r2c's rules, not Response's noise, and the measure stays strict |

### The flat peak (2026-11-24, after A-3)

| # | Question | Status | Answer |
|---|---|---|---|
| D64 | Almost every deviation left on the shear cases traces to one item: where the shear profile iteration does not settle, or a state sits on a flat or slowly changing part of the curve, r2c and Response reach different states (D47, D61, the parked I-girders that end early, and how shear responses end, D1's Won't). Put into Response's own state, r2c agrees within about 3 %: the rules are right, the path to the state differs. Accepted one by one so far (D50); taken up in step A-1c with two approaches, without breaking through | decided, owner 2026-11-24 | **Take it up now, as step A-4, before widening further,** if it is confirmed as the main source. First measure how many of the misses on the set and the parked cases trace to it; if it is not the main source, say so and stop. New since step A-1c: the state-substitution diagnostic (the rules agree, the path does not), Response's non-repeatability in the stages it puts in (D63: something not set by the input, such as what a stage starts from), and 50 shear responses to test on. The bounds stand: two approaches, each a rule read from the binary; how a shear response ends stays a Won't as a target, but any ending it brings in line is welcome. D62's three softening cases are its diagnostics. If it does not break through: one named limitation of r2c, for the owner to decide at the end of phase A **Done 2026-11-24** (step A-4, log 2026-11-24-01): confirmed as the main source (89 % of the view misses on shear cases are the state reached); it is the path, and the path is the tries Response makes where a stage does not settle; two approaches, one in the kernel with no effect, one not kept by the bound; not broken through. D65 to D68 came out of it |

### Left by step A-4 (new, 2026-11-24)

| # | Question | Status | Answer |
|---|---|---|---|
| D65 | **Is reading the running program within "read the binary" (D34)?** To see why Response's stages are where they are, the developer ran Response as r2x runs it for a capture, started under a small tracer of his own (`tools/rtrace.py`, `tools/rtrace.c`). The tracer stops the program at five places in its stage control, reads numbers from its memory (targets, the step, the profile error, strains, loads) and lets it go on. Nothing in the program or its folder is changed, no decompiled code is involved, and the capture comes out as without it on most cases. The log is Response's own numbers and is kept outside the repository. Two things the owner should know before deciding: on four of 16 cases r2x's wait for Response to finish was upset and the run was cut short, and on two cases Response gave another number of stages than in its capture, which says its result depends on timing | decided, owner 2026-11-24 (suggestion approved) | **Confirm, as a diagnostic.** Rules still go in only when read from the binary as well, with their address; what is only observed is marked observed. A traced run is not reference data: the tracer changes timing, and Response's result can depend on it |
| D66 | **The named limitation.** The item of D64 did not break through in its two approaches: *"where a stage does not settle, r2c and Response make different tries, and from there they are on different stages"*. It is what is behind D47, D48, D61, the early end and most shear endings. It has three parts (table "Where r2c's tries part from Response's"): Response's solve gives up where r2c's finds a state; a stage not settled after 16 passes is kept or refused by a margin of a per cent; and Response itself does not repeat such tries (D63, and seen again under the tracer). Whether a difference of this kind matters for a section's assessment is structural, and the owner's | decided, owner 2026-11-24 (suggestion approved) | **Record it as one named limitation of r2c: "where a stage does not settle, r2c and Response make different tries"**, for the owner to decide at the end of phase A. D47, D48 and D61 stay known deviations under it. No third attempt now; the one described stays on record |
| D67 | **D62's three softening cases: do they join the set?** As diagnostics they did not move. Vecchio-Collins 1992-A is inside on peak, rising branch and shape (−3.0 %, 3.7 %, same). Vecchio-Collins 1986 is outside on shape, Hsu-Zhang on rising branch (6.9 %) and shape: on both r2c's curve has a fall of load before the web cracks that Response's has not, and both part from Response's tries early (softening 2 at a stage not settled after 16 passes, softening 14 at a stage put in between that Response drops) | decided, owner 2026-11-24 (suggestion approved) | **Vecchio-Collins 1992-A (`igirder-csoft3-m2v`) joins the set; Vecchio-Collins 1986 and Hsu-Zhang stay parked as diagnostics** until D66 is decided |
| D68 | **What comes next.** By D41's order the variables left are the settings of the section and units (the given crack spacings of D60, US units, kg and cm) and material factors. Two parked cases in US units at M/V = 1 ft are outside on rising branch and shape, and one regression guard on them fails (Risks) | decided, owner 2026-11-24 (suggestion approved, widened) | **Step A-5: settings of the section, units and material factors,** each case captured three times first (D57), after a bounded look (one approach) at the I-girder's shear views where its web cracks. **The loads not yet in the set** (shrinkage, thermal gradient, where the axial load acts) are a group of their own: in A-5 if time allows, otherwise step A-6 |

### Left by step A-5 (new, 2026-11-24)

| # | Question | Status | Answer |
|---|---|---|---|
| D69 | **The slopes rule: a rule of the shear calculation read from the program is written and switched off, because one Must goes outside with it.** What it is and what it moves is in "The slopes rule" above. For it: it is the program's rule, and with it r2c's calculated shear stress in Response's own states is Response's own (309 stages off before, 80 after, of 2,007); 45 checks come inside on the 52 cases; the rising branch of both US-units cases comes inside (a Must on two new cases); the failing regression guard passes; two of D62's three softening diagnostics come inside on every Must; the parked I-girder's early end goes. Against it: **the shape of Newbeam with elasto-plastic tension stiffening goes outside** (r2c now follows Response's fall of load after the peak and then recovers 1.4 % above its first top, where Response's response ends at 212 kN of 219); two Should views at the peak of the column with interlocking hoops go outside (5.5, 9.0 %); V alone ends differently (post-peak 3.6 to 41 %); on the parked cases Mehlhorn ends early (−13.2 %) and Vecchio-Collins 1982 loses its rising branch (22 %). The no-regression bound says a shape may not go outside, so it is off. This is the pattern of D46 and D49 | decided, owner 2026-11-24 | **Switch it on. The shape of Newbeam with elasto-plastic tension stiffening is accepted as a known deviation (r2c carrying on after Response's last stage).** Carried out at the start of step A-6. The developer's suggestion, as it stood: switch it on, and accept the shape of the elasto-plastic case as a known deviation: the point the measure reads is r2c carrying on after Response's last stage, which belongs to how a shear response ends (a Won't, D1). The other four checks that go outside are recorded with it. The regression limit of the elasto-plastic case is then reset in its own commit. Other options: leave it off (the US-units rising branches then stay outside, D70); or switch it on only for the softening models where the program counts no softening slope (not suggested: that is half of the program's rule) |
| D70 | **The two US-units cases at M/V = 1 ft are in the set with two Must misses each: rising branch (12.7 and 8.2 %) and shape (one fall of load before the peak where Response has two).** Not units: Response's and r2c's US responses are their SI responses after conversion (above). The rising branch is the slopes rule: inside with it on (4.4 and 2.2 %). The shape is the named limitation: r2c makes Response's first 27 tries one for one, then Response's solve of a stage gives up where r2c keeps a stage that has not settled, and from there the two are on different stages. Their Should and Could views are outside for the same two reasons (42 checks; 26 with the rule on). Response itself is unsteady here: its own two US responses differ by 5 to 15 % on the way up | decided, owner 2026-11-24 | **Accepted as known deviations: the shape under D66, the rising branch as it stands with D69 on.** The suggestion, as it stood: accept as known deviations, and the two stand in the set: the shape under the named limitation (D66), the rising branch until D69 is decided. Other option: park the two again until D66 is decided, as with the two softening cases of D67 |
| D71 | **Two Should checks outside at the peak of the CSA shear case** (shear stress 11.9 %, transverse bond 11.0 %). They came with the rule for the material factors, which is what brought the two CSA moment cases inside on a Must; before it both were inside. In Response's own state at that stage r2c is 0.2 and 0.0 % off, so it is the state: the top of this curve is flat (157.7, 160.6, 159.5 kN while the shear strain doubles), r2c's stage there has not converged (1.1 % against 1 %), and the difference is four nodes at the top of the cracked zone. With the slopes rule on they are inside | decided, owner 2026-11-24 | **Both Should checks accepted as known deviations under D66** |
| D72 | **Reading of the brief, for the owner to confirm: 14 cases, where the brief named eleven.** "Propose the list" was read as leave to add the three other parked cases whose variable is the units (US units under M; the US file with shear; the US file solved in SI). They were captured three times and moved with the rest. Two of them are inside on everything; the third is one of the two of D70 | decided, owner 2026-11-24 | **Confirmed** |
| D73 | **What comes next.** Part 4 was not started beyond its captures. The loads group is three cases; one meets everything, two are outside on Must views, and the thermal gradient points at which strain the views show under a thermal profile ("The loads group"). After it, what is parked is the softening models on the I-girder, Newbeam with no input and with negative elevations, the T-beam and the I-girder at M/V = 2 m, and the refused cases | decided, owner 2026-11-24 (approved) | **Step A-6: the loads group** (shrinkage, thermal gradient, where the axial load acts), with D69 carried out first, since it changes the shear cases the step is measured against. Then the owner's review of what phase A still lacks before phase B |

### Left by step A-6 (new, 2026-11-24)

| # | Question | Status | Answer |
|---|---|---|---|
| D74 | **Reading of the owner's answer to D69, for the owner to confirm.** The answer names the shape of Newbeam with elasto-plastic tension stiffening. Four other checks went outside with the rule, as D69 listed: two views at the peak of the column with interlocking hoops (principal tensile stress 2.2 to 5.5 %, transverse bond 2.7 to 9.0 %; with them that case's Should), and the ending of V alone (post-peak 3.6 to 41 %; how a shear response ends, a Won't). The developer read the answer as covering them and recorded them as known deviations with the rule. The two views on the column are the state on a flat peak: both are inside with r2c in Response's own state (D66). The regression limit of the elasto-plastic case was reset in its own commit (its peak is now r2c's top after Response's last stage, +1.5 %) | decided, owner 2026-11-24 (the brief): accepted as the developer suggested | **Confirm:** the two views on the column with interlocking hoops are known deviations under D66, and V alone's ending is a Won't |
| D75 | **One Should check outside on the shrinkage case: transverse bond at its last stage, 6.1 %.** Not a state and not a rule. Where the concrete is in compression the answer is the same at every point (r2c: a stirrup stress of −59.06 MPa at each), and Response's own calculation of it stops at a tolerance, so its values differ a little from point to point (−59.06 to −59.69 MPa). The bond chart is the difference between neighbouring points, so it shows 0.05 to 0.07 MPa there on a chart of 1.06. Bringing it inside would mean copying the program's iteration step for step to reproduce its rounding | decided, owner 2026-11-24 (the brief): accepted as the developer suggested | **Accept as a known deviation.** It is the kind of match the stance in `docs/acceptance.md` says not to chase. Other option: exempt transverse bond on cases without shear |
| D76 | **Should and Could misses on the set that are on record but have never had a decision of their own.** Found while answering the owner's question for this step (every case: criteria met, or an accepted deviation?). Three Should: transverse bond at the peak of "M constant, then M + V" (8.5 %; the state on a flat peak, D66's kind); transverse bond at cracking of "N + M + V increasing together" (71.5 % on a chart of 0.1 MPa; the state, D66's kind); shear on the crack where the web of the I-girder with Vecchio-Collins 1992-A cracks (13.5 %; not the state; one approach was allowed in step A-5 and did not settle it). Two Could, one chart each, 100 %, not investigated: diagonal spacing at cracking under tension, and longitudinal bond under no load | decided, owner 2026-11-24 (the brief): accepted as the developer suggested | **Accept all five as known deviations for phase A:** the first two under D66; the shear on the crack as its own item, to be taken up with the softening models in phase B; the two Could charts as they are. Other option: a bounded look at the two Could charts (one approach each) before closing |
| D77 | **Is phase A finished, and what comes next?** Every Must on the 55 cases is met or has the owner's acceptance (section "Phase A against its exit criteria, case by case"). The Should on shear views is not met (12 of the 27 shear cases), and 65 of the 72 checks outside there are the named limitation, which the owner left to decide at the end of phase A (D66). The loads group was the last variable in D41's order. What is not in the set: 14 softening models on the I-girder, the I-girder and T-beam at M/V = 2 m, two Newbeam cases that are inside on everything, and the refused cases | decided, owner 2026-11-24 (the brief): accepted as the developer suggested | **Close phase A, with three things settled first, all the owner's:** (1) D66: accept the named limitation for phase A and carry it into phase B as its first item, since the measure it needs (tries held one for one to the running program) exists now. (2) D74 to D76. (3) Move in the two softening diagnostics of D62 (Vecchio-Collins 1986, Hsu-Zhang), which are inside on every Must since D69, and Newbeam with no input and with negative elevations, in a short meta-development step. Then the review of the test set and targets that starts phase B. Other option: one more phase A step on D66 before closing |

### The end-of-phase review (new, 2026-11-24)

One decision per entry of the review, in the order of the page. Each can be answered: keep
accepted, make it a named limitation, an owner's override, take it up again, or move the
check to another tier. The independent suggestion is the assessing agent's own closing
line, shortened where long; its file has the whole.

| # | Question | Status | The developer suggests | The independent assessment (its verdict on the developer's reason; its suggestion) |
|---|---|---|---|---|
| D78 | **Entry 6: The circular column under axial load alone, after its peak** (Must; 20.0× target; 1 case, 11 checks). Keep the owner's override (C2), or clone what Response does after the peak? Accepted so far by C2, D12. | decided, owner 2026-11-24 (the brief): accepted as the developer suggested | Keep the override. It is the owner's ruling that Response looks wrong here; nothing new was learnt in phase A. | *Supports.* owner's override - the measured parts bear out that the two programs differ only in the state taken after the peak, which is what the existing override (C2) already covers, provided this section is confirmed as the circular column; the origin in Response … |
| D79 | **Entry 2: Shear alone: a fall of load at cracking that r2c's curve does not show** (Must; shape differs; views up to 20.0× target; 1 case, 15 checks). Keep accepted (D32, D49), take it up again, or change how the measure reads a fall of load and matches the stage? Accepted so far by D32, D49. | decided, owner 2026-11-24 (the brief): accepted as the developer suggested | Keep accepted for phase A, and put the measure's reading of stages across cracking on the list for the review of targets that opens phase B (the pattern the owner noted under D49). | *Supports.* take up again - the shape miss is a Must whose cause the developer says was not read, and the two diagnostics that would narrow it (the trace around the fall, and the views at r2c's own stage after its drop) have not been run. |
| D80 | **Entry 4: Axial tension: one rising point fewer before the fall at cracking** (Must; shape differs; 1 case, 1 check). Keep accepted (D36), or finish Response's solve for a stepped axial strain in phase B? Accepted so far by D36. | decided, owner 2026-11-24 (the brief): accepted as the developer suggested | Keep accepted for phase A; carry the half-built solve into phase B as D36 already says. | *Does not decide.* take up again - it is a Must check outside target whose claimed cause and claimed fix (the switched-on run, and the two Must views it is said to push outside) are stated but not shown in the evidence, so the acceptance rests on an untested account. |
| D81 | **Entry 13: Axial tension: the Diagonal Spacing chart at cracking** (Could; 20.0× target; 1 case, 1 check). Accept as it is, or one bounded look (one approach)? Takes in what was asked under D76. | decided, owner 2026-11-24 (the brief): accepted as the developer suggested | Take up with the tension shape in phase B: the evidence gathered for this review says it is the stage compared, not the chart's rule. | *Supports.* take up again - the measured part holds but stops short of a cause, and the same early fall changes the order of the curve's features, which is a Must, so one trace of the tries around stages 11 to 13 is worth its cost. |
| D82 | **Entry 14: No load: the Longitudinal Average Bond chart** (Could; 20.0× target; 1 case, 1 check). Accept as it is, or one bounded look (one approach)? Takes in what was asked under D76. | decided, owner 2026-11-24 (the brief): accepted as the developer suggested | Accept for phase A. A section under no load has one stage and a bond chart of next to nothing; a bounded look in phase B if the owner wants the Could tier closed. | *Supports.* take up again - the cause is unknown, nothing has been read or tried, and the miss is 20 × target, so one bounded reading of Response's rule for this view is the least that would let it be accepted or closed on grounds. |
| D83 | **Entry 12: Shrinkage: transverse bond at the last stage, where the stirrups are in uniform compression** (Should; 1.2× target; 1 case, 1 check). Accept as a known deviation (D75), or leave transverse bond unassessed on cases without shear? Takes in what was asked under D75. | decided, owner 2026-11-24 (the brief): accepted as the developer suggested | Accept as a known deviation, as suggested under D75. | *Does not decide.* **Disagrees in part** (above). take up again - the part the explanation depends on (a tolerance, not a missing rule) is untested, the five-node block does not look like stopping scatter, and one diagnostic short of copying the iteration would settle it. |
| D84 | **Entry 3: The I-girder with shear: a stage where the top cracks close, which Response does not keep** (Must; shape differs; 1 case, 1 check). Keep accepted (D48, D50, D63), make it part of the named limitation, or take it up again? Accepted so far by D48, D50, D63. | decided, owner 2026-11-24 (the brief): accepted as the developer suggested | Keep accepted, as its own item beside the named limitation: Response does not repeat itself on this case, so there is no single response to clone. | *Supports.* **Disagrees in part** (above). take up again - the check is a Must, the mechanism is measured but its cause is not read, and Response's failure at this try appears repeatable, so it is likely a rule of the binary's solve that one diagnostic (the iterations of try 6 in both programs) could … |
| D85 | **Entry 5: Elasto-plastic tension stiffening: r2c carries on after Response's last stage** (Must; shape differs; 1 case, 1 check). Keep accepted (D69) as a shape, or count it with how a shear response ends (the Won't tier)? Accepted so far by D69. | decided, owner 2026-11-24 (the brief): accepted as the developer suggested | Keep accepted. Whether it is a shape or an ending is the owner's reading; the measure is not changed for it. | *Does not decide.* **Disagrees in part** (above). take up again - the trace places the split at a single decision to keep an unsolved try that Response rejects, which is a rule of the stage control that can be read and checked, and the developer's account neither looked into it nor tested its one causal … |
| D86 | **Entry 7: Shear on Crack: a limit line that one program draws and the other does not** (Should; 21.3× target; 1 case, 1 check). Keep accepted (D61, D38's kind), or take up the rule for drawing the line? Accepted so far by D61. | decided, owner 2026-11-24 (the brief): accepted as the developer suggested | Keep accepted: the rule is the program's; which side of it a state falls on follows from the state on a flat peak. | *Does not decide.* **Disagrees in part** (above). named limitation - the rules give Response's chart in Response's state, so the miss comes from the difference of state on the flat peak (the shifted step as well as the extra line), which should be recorded as such and not as a line-drawing matter, with the … |
| D87 | **Entry 11: Tension stiffening factor 0.5: transverse bond around cracking, on a chart of about 0.1 MPa** (Should; 1.3× target; 1 case, 2 checks). Keep accepted (D61), or leave a bond chart this small unassessed? Accepted so far by D61. | decided, owner 2026-11-24 (the brief): accepted as the developer suggested | Keep accepted. Whether a chart of 0.1 MPa should be assessed at all is a question for the review of targets. | *Does not decide.* keep accepted - the deviation is small, in the Should tier and openly recorded, but its cause is untested, so it should stay assessed and not be dropped on the unproved ground that the chart is small. |
| D88 | **Entry 9: The I-girder with Vecchio-Collins 1992-A: shear on the crack where the web cracks** (Should; 2.7× target; 1 case, 1 check). Accept as its own known deviation (D76), or take it up before the softening models come in? Takes in what was asked under D76. | decided, owner 2026-11-24 (the brief): accepted as the developer suggested | Accept for phase A as its own item, and take it up first when the softening models on the I-girder join in phase B: it is outside in Response's own state, so it is not the named limitation. | *Supports.* take up again - the developer's reason stops at "not the state" and names no cause, while the evidence already places the miss at two depths and one comparison of the crack state there would likely say which rule is wrong. |
| D89 | **Entry 10: Tamai tension stiffening: shear on the crack at the top of the cracked zone** (Should; 2.1× target; 1 case, 1 check). Keep accepted (D61), or look at it with the other shear-on-crack entry? Accepted so far by D61. | decided, owner 2026-11-24 (the brief): accepted as the developer suggested | Keep accepted for phase A, and look at it together with the I-girder's shear on the crack: both are outside in Response's own state. | *Does not decide.* **Disagrees in part** (above). take up again - the reason offered is untested, its one checkable detail (one node) is not what the chart shows, and r2c's view on Response's own depths at stage 38 would settle whether this is layering or a rule. |
| D90 | **Entry 8: Transverse bond at the end of the stirrups, outside in Response's own state too** (Should; 5.7× target; 4 cases, 5 checks). Keep accepted (D46, D47, D49, D70), take the bond chart's rule up again, or leave this chart unassessed at the stirrups' end? Accepted so far by D46, D47, D49, D70. | decided, owner 2026-11-24 (the brief): accepted as the developer suggested | Keep accepted for phase A; one bounded look at the bond rule on a hoop and at a stirrup's end in phase B. This is the entry where the developer's reason is weakest. | *Does not decide.* **Disagrees in part** (above). take up again - the cause is untested, its stated location (the stirrups' end) does not match where the charts differ, and two cheap runs (bond.py on r2c's own record and on the US cases) would show whether the fault is in r2c's rule, its stirrup stresses or … |
| D91 | **Entry 1: Where a stage does not settle, r2c and Response make different tries (the named limitation)** (Must; shape differs; views up to 14.3× target; 11 cases, 50 checks). The decision D66 left for the end of phase A: accept the named limitation for phase A, make it an owner's override, move the shear views it governs down a tier, or allow the one further attempt on record? Accepted so far by D46, D47, D49, D50, D61, D70, D71. Takes in what was asked under D74, D76. | decided, owner 2026-11-24 (the brief): accepted as the developer suggested | Accept it for phase A as a named limitation and make the one further attempt (tries held one for one to the running program) the first item of phase B. | *Does not decide.* **Disagrees in part** (above). take up again - the two Must shape checks are not explained by the tries (both falls are in r2c's curves, the first just under what looks like a threshold of the measure), so the shape reading should be examined before the Should and Could views are accepted … |
| D92 | **Choices the developer made in building the review, for the owner to confirm or change.** (a) A shape that differs has no size, so within its tier such an entry is ranked first, the one with more cases before the one with fewer. (b) The one chart of an entry is the control curve, r2c over Response, with the compared stage marked, also where the check is a detail view; drawing the view itself would need the run to keep r2c's view lines. (c) A cell of the grid is "met with accepted deviations" only when every check outside in it has a decision of the owner; one check without makes it "not met". (d) The trend has a point for A-1, A-1b and A-1c each, counted with today's measure. (e) Before any review has been held, "what changed" is counted from the step before the last; after this one, from a tag the developer sets when the owner has answered. (f) The assessor is shown the developer's reason only after writing its own, and the developer does not edit its file but may answer beside it | decided, owner 2026-11-24 (the brief): accepted as the developer suggested | Confirm (a) to (f). On (b): add the view itself as a second chart in phase B if the owner misses it | Not assessed: about the review, not an entry |
| D93 | **A correction to the record behind D70, found by the independent assessment and confirmed by measurement.** D70 accepted the shape of the two US-units cases "under D66": r2c was said to have one fall of load before the peak where Response has two, because the two programs' tries part. Not so. r2c has both falls, at Response's stages. The first is 1.99 and 1.97 % of the peak in r2c and 2.06 and 2.07 % in Response, the measure counts a fall from 2 %, and it comes at stage 12, before the tries part at the 29th (`python tools/falls.py`). So these two Must misses are V alone's kind (D32: a fall just under what the measure counts), 0.1 % of the peak from agreeing. The owner's acceptance stands as given, but its ground was wrong, and it is the owner's to give again. The summary's count "three shapes fall under D66" should read one at most (the I-girder with shear) | decided, owner 2026-11-24 (the brief): accepted as the developer suggested | **Re-decide D70's shape on the right ground:** accept the two as known deviations of D32's kind, and move them on the page from the named limitation to an entry with V alone. Whether the measure should read a fall of 1.99 % beside one of 2.06 % as the same feature is a change to the measure, for the review of targets that opens phase B (the option D32 left open). No kernel work is suggested: peak and rising branch are inside | *Raised by the assessor of entry 1* (take up again: "the shape reading should be examined before the Should and Could views are accepted as a named limitation") |

### The source rule (2026-11-22, after A2)

| # | Question | Status | Answer |
|---|---|---|---|
| D34 | Which source decides how r2c calculates. Until now the thesis was the basis and the binary was read only to answer questions, so every difference between them came to the owner (D21, D22, D30 and others) | decided, owner 2026-11-22 | **The manual decides what exists; the binary decides how it calculates**, including the solver and how a response ends. Where they differ, follow the binary without asking. The thesis guides reading the binary and supplies names and explanation. Exceptions: the owner's overrides only (`docs/acceptance.md`: C2, D12; shear endings stay a Won't, D1). Each rule is written fresh from understanding the routine, not transliterated from decompiled code, and its source recorded in `docs/kernel.md`. In CLAUDE.md and `docs/acceptance.md` |

### The next increment

| # | Question | Status | Answer |
|---|---|---|---|
| D26 | What the first increment on the exit criteria should be | decided, owner 2026-11-22 (suggestion approved, as ranked) | **Increment A2: the Musts without shear, with the measures put right first.** Its parts are ranked below |

The parts of A2, ranked by how much of a Must each closes (the Musts: peak, rising branch,
shape, and the views of the stress state under moment and axial load). Peak is met.

1. **The measures, with the owner** (meta-development). **Done 2026-11-22** (D13, D25, D27,
   D28): shape 15 of 17; the view Must is counted on its own, 2 of 8 inside.
2. **Principal tensile stress at the crack front** (kernel). **Done 2026-11-22:** inside at
   four of five stages; D29 and D30 for the rest.
3. **Steel stress at a crack**, under N + M and under tension. **Done 2026-11-22:** inside.
4. **Tension: the order of cracking and the fall of load.** **Stopped 2026-11-22:** D31.
5. **V alone: the fall of load before the peak. M/V = 0.5 m: the recovery after a fall of
   load.** **2026-11-22:** M/V = 0.5 m inside; V alone investigated, D32.

Also in A2, before part 2: several sections in one file and the horizontal tie are refused
(D23). **Done 2026-11-22.**

Not in A2: the ending of −M (a Should), the views related to shear (Should) and to cracking
(Could), speed.

### Closed by the owner's stance

Settled by "no structural assessment of results" (owner, 2026-11-21) and need no answer: is a
peak after a fall of load the one that matters (Response's largest is used); dm-n1n's failure
mode; whether r2c's states beyond Response's failure are real; Liping LB1 at +1.8 %; findings
H and I (views are now covered by D2).

## Risks

- **Review load.** Development runs faster than the owner can review it. This page is the
  answer: one page per session, not one log per step.
- **The review's reasons are the developer's, and seven of fourteen were contradicted in
  part by an assessor that had only the evidence** (section "The end-of-phase review").
  One changed the record (D93). The other reasons marked "inferred" on the page should be
  read with that in mind.
- **Two older statements on this page are now known to be wrong** and are left as they
  were written, with the correction beside them: D70's ground for the US-units shapes
  (D93), and D76's "chart of 0.1 MPa" (section "The end-of-phase review").
- **The review page follows the results, the evidence does not.** After a new run of
  record the page is rebuilt by CI, but the own-state measurements and the evidence
  files need `python tools/evidence.py` on the owner's machine (the archive), and a new
  deviation shows as "not classified" until then (`python tools/check.py` warns).
- **Unattended runs** without a scoped GitHub token (setup, not yet done). Branch protection on
  `main` and auto-delete of merged branches are on (owner, 2026-11-22).
- **The set is wider, and the parked cases fewer.** 55 cases are in; 30 are parked, 19 of
  which r2c solves. The parked cases are not run on every change, so a change that
  breaks one of them shows only when they are run again.
- **The Should on shear views is not met and is not getting nearer.** 12 of the 27
  shear cases are inside. 65 of the 72 checks outside are a state that does not settle
  (D66), and the measure reads one stage there. Closing phase A with it open is the
  owner's call (D77).
- **What moved on the parked cases in step A-6: nothing** (the 30 that remain, run once
  at the end on the present kernel; measured, `python tools/changes.py` against the
  parked run of step A-5 with the slopes rule on; not a run of record). Against the
  parked run with the rule off it is D69's effect, as measured then: 116 checks in, 42
  out. Of the 19 r2c solves, 9 are inside on peak, rising branch and shape. Outside:
  nine I-girders with shear (softening 0, 1, 5, 6, 7, 8, 9, 11, and the default at
  M/V = 2 m) and the T-beam at M/V = 2 m (+6.5 %). One I-girder ends early (Mehlhorn,
  softening 6: peak −13.2 %; before D69 it was softening 12, which is now inside). The
  two softening diagnostics of D62 are inside on every Must (Vecchio-Collins 1986:
  +0.0 %, 0.6 %, shape the same; Hsu-Zhang: +0.4 %, 0.3 %, the same). 2 of the 17
  parked shear responses end as Response's does.
- **With the slopes rule on, some things are worse than before** (accepted with D69;
  D74): a shape on the set, two views on the column with interlocking hoops, V alone's
  ending; on the parked cases Mehlhorn ends early and Vecchio-Collins 1982 has lost its
  rising branch (22 %).
- **Two things in the new shrinkage rules are inferred, not read:** that the offset
  across the member is the shrinkage profile alone (a second table of the program adds
  to it along the member: taken to be the strain discontinuity, out of scope), and which
  heights the program walks over to find the tension zone besides the profile's own
  (taken to be the outline's). Both cases of the set are rectangular with three profile
  points; neither assumption can show there.
- **The shrinkage rules were never run with shear.** No fixture has shrinkage and
  shear together. The node handles the offset the same way with shear, as read, but
  nothing compares it.
- **Shear on the crack where the I-girder's web cracks is still 13.5 % off** on the
  softening case in the set, with the slopes rule on or off, and in Response's own
  state too. The one approach of this step settled the shear stress and not this. A
  known deviation (`docs/status.md`); not looked into further.
- **Three softening models are not Response's to within a point even with the slopes
  rule** (Maekawa, Mehlhorn, Porasz-Collins: r2c's calculated shear stress 1.5 to 2.0 %
  off where Response's own is 0.5 %). All parked. Where the softening sits at a bound
  was read from the program; what is left was not looked into.
- **One formula of the program is taken over with a sign that looks wrong**
  (Vecchio-Collins 1992-B, in the slopes rule). It fits Response's own figures better
  than the formula's own slope does, on the one capture there is. A parked case; the rule is on since D69.
- **The tracer is a new dependency of the diagnostics, not of r2c** (D65): it needs
  r2x, Wine and the compiler r2x's worker already needs. On four of 16 cases it upset
  r2x's wait for Response to finish; the logs are good up to there.
- **Response's result depends on timing on some cases** (seen under the tracer: M/V =
  2 m and V alone gave another number of stages). The fixtures of those cases were
  captured once each without the tracer; D57's three captures were made for the cases
  that joined since, not for the first 29. (D63.)
- **One more test of the program's pass routine is not in r2c** (under control of the
  shear strain, a stage whose extreme fibre is near cracking is kept unconverged from
  the twelfth pass). No traced case shows it deciding anything.
- **`newbeam-mv-md2` does not repeat in Response to the last digit** (D57): four captures,
  the same stages, small differences at a few of them, none at a compared stage. The
  fixture is one of the four.
- **Two tools do not convert units** (`tools/spacing.py`, `tools/bond.py`): on a record in
  US or kg-cm units they report differences that are only the unit. The comparison
  itself (`tools/compare.py`) is in each record's own units and is not affected.
- **The shear profile iteration is not resolved** (D50, D64, now D66), and the parked I-girders with
  shear will be set members when the softening models come in (D62): an early end will
  be a Must there. Of the three proposed, one is in the set and the other two are inside
  on every Must since D69. One of the 14 parked ones ends early now (softening 6), and
  which one it is has changed with every change to the shear calculation.
- **A rule taken over in the reported state only.** A node with next to no shear strain
  is reported as Response reports it (no transverse strain, no stirrups), but its forces
  are still evaluated r2c's way. The difference in the forces is taken to be nothing
  (stirrups carry no axial load or moment); it was not measured by writing the other
  form. Which nodes these are near a face is not Response's node for node.
- **Four rules of the program are in the code and switched off** (`docs/status.md`).
  Each is one more thing to keep working while it is unused. The slopes rule is no
  longer one of them (D69).
- **Part of the crack spacing routines was not read:** they branch on a setting of the
  section that could not be named. The branch taken over fits every chart compared,
  since step A-5 also with crack spacings given and with the CSA factors (to 0.001 and
  0.05 mm) and, by the view checks, in kg-cm units.
- **A stage control status that the program never returns with shear** is still acted on
  in r2c (it carries on from a solve that has not closed if it is nearly balanced). Found
  while reading the solve; left as it is, because taking it out is a change with no
  check to weigh it by. It is noted in `docs/status.md`.
- **One inferred detail in the new layering:** which side the middle node of the thin layer
  belongs to (the wider one) is taken from Response's charts on one section, not read.
- **No regression test of the set fails now.** The guard on Newbeam in US units at
  M/V = 1 ft passes since D69 (peak 0.1 % under Response's). `python tools/limits.py
  VERIFY_OUT`: 54 cases checked against the run of record, none over.
- **Still standing on the parked cases:** nine I-girder cases with shear outside on peak,
  rising branch or shape; the T-beam at M/V = 2 m on its peak (+6.5 %).
- **Response is not repeatable on three cases found so far**, all on the I-girder with
  shear (D57, D63): the one in the set and softening 11, both at M/V = 1 m, and
  softening 16 at M/V = 2 m. Each time the difference is whether stages put in while
  closing in on an event are kept. A fixture is one capture, so on such a case it holds
  one of the variants. The eight new cases and 16 of the 18 parked softening cases
  repeated exactly in four captures each; the other 30 parked cases have one capture.
- **The rule on unstable views does little** (D56 carried out, D59): 14 checks of 2,961 are
  left unassessed, all of them checks r2c is inside on, eight of them Musts (listed
  above). Views that Response itself changes from stage to stage without returning (the
  bond chart with prestrained stirrups) are assessed as they stand.
- **Speed.** Not worked on. The longest case of the set is now More Detail with shear,
  97 s (measured, the run of record); the whole set was not timed in this step.

---

# The record from the brief to 0.9.1, closed 2026-12-08

**This part is history too.** It is what the status page and the page for the owner said
when work on r2c stopped at 0.9.1 (tag `v0.9.1`), moved here word for word on 2026-12-08
when r2c became r2's default kernel and was set aside. The increments themselves are in
`docs/log/` (2026-11-24-05 to 2026-11-29-16, and the housekeeping of 2026-12-08). Unlike
the part above, the list of leads below ("If work on accuracy goes on") is where the
kernel's next work would start; check each against the code before relying on it.
Numbers are as measured then.

## The page for the owner as it stood at 0.9.1 (2026-11-29, answers of 2026-11-30)

For the owner, 2026-11-29, at the end of the work on your brief for 0.9.1 (`docs/briefs/0.9.1.md`, stream K1).
**Its six items are done and its convergence test is met; 0.9.1 is ready for you to tag.** No kernel tuning;
0.9.0's sign-off stands as it was.

### The convergence test

1. **The three gaps are closed**: `tools/carries.py` gives 182 of 182 on every line (`docs/output-check.md`).
2. **Results unchanged except where intended** (182 development records, 0.9.0's beside 0.9.1's): all 182 have
   the new second line at stage 0 and nothing else moved for it; beyond that 48 records moved: 1 for the initial
   shear, 1 for the increment of 0,0,0, 46 (all with shear) for the layer order. Counted in the log.
3. **No total fell**: no check of any development case changed side; every held-out total is as it was.
4. **r2's calls work**: `r2c solve FILE [options] --stage all --views all --stdout`, `r2c --version`, the exit
   statuses (tests, and by hand on a case with shear).

### What changed, and what was needed from the owner

The first set was scored once, at the end: every total as increment 11's. The second set was not scored.

**What changed**

- **The record carries what r2x's does**: the second Shear Stress line at stage 0; the zero increment's second
  stage; `input-sha256` on every record solved from a file. Progress lines on standard error for r2.
- **Layer order no longer shows**: layers are read from the bottom up. Top down, tried first, broke Response's
  mesh on the I-girder and Cm4; bottom up is the order Response's own mesh shows.
- **Under an initial shear r2c's first stage had no shear at all.** It is now solved with it and gives Response's
  stage 0 chart to the printed digit (one development case; no held-out case has an initial shear).

**Needed from the owner**

1. **The tag.** Your answers of 2026-11-30 are recorded (the log): the version is 0.9.1; the initial-shear fix
   stays in the kernel; no `health --quick` in r2c. Suggested: merge this branch and tag `v0.9.1` on the merge.

## The status page's plan as it stood at 0.9.1

**The work in hand is r2c 0.9.1, the version r2 pins: the owner's brief for it is
`docs/briefs/0.9.1.md`** (stream K1). `docs/brief.md` stays the brief for r2c as a whole.
Its six items are done and its convergence test is met (`docs/log/2026-11-29-16.md`);
the owner has answered its questions (2026-11-30: the version is 0.9.1, the initial-shear
fix stays, no `health --quick`) and tags 0.9.1.

### Next (as it stood)

**Version 0.9.0 is handed over to r2** (tag `v0.9.0`; owner, 2026-11-27). Signed off:
without shear, as a stand-in for Response; with shear, the control curves up to
Response's peak. Not signed off: strength with shear past Response's last stage. Priority
1 with shear is held to the uncut reading and is not met (`docs/brief.md`).

**1.0.0 (owner, 2026-11-27)** is reached when r2 is implemented and the owner has signed
off validation of the test set through it. Until then versions are 0.x: a change to
anything `docs/output.md` fixes raises the minor version, as an addition does.

**0.9.1 (the owner's brief `docs/briefs/0.9.1.md`, 2026-11-29) closes what r2 found
missing or wrong**, with no kernel tuning: the three gaps in what the record carries
beside r2x's (`python tools/carries.py ARCHIVE VERIFY_OUT` gives 182 of 182 on every
line, `docs/output-check.md`); the longitudinal layers read from the bottom up whatever
their order in the file (`inputs._layer_order`; the base layers of the mesh walk them in
order, and bottom up gives Response's mesh); progress lines on standard error away from a
terminal (`src/r2c/display.py`); `input-sha256` in every record solved from a file, the
development runs included (`tools/verify.py` solves the Newbeam cases from Response's own
file); under a constant shear the first stage carries it (`Shear.initial_shear`). What
changed for a reader of the record is in `docs/output.md`, "What changed in 0.9.1".
Left as found and listed in `docs/deviations.md`: a prestressed T-beam in kg-cm units
that r2c does not solve and Response does (r2's `quick-kgcm-tbeam`; deferred by the
owner, not looked into); at the initial load Response's Long.
Average Bond chart has values and r2c's none; a constant shear with an increment of
0,0,0. `python tools/firststage.py ARCHIVE VERIFY_OUT` sets stage 0 of the two programs'
whole records side by side, chart by chart.

**After that (owner, 2026-11-27): the crushing-web refusal rule**, written and off
(`Shear.code_by_layers`; "Which nodes are uniaxial" below is where to start). It is the
first kernel work, **after r2's comparison view exists**, and not before; and it needs **a
new held-out set first** (`tools/heldout.py build` with a new recipe). Both present sets
were opened case by case at the finish (`docs/assessment.md`), so neither is held out
any longer, and their cases must not be tuned against as if they were unseen. Until
then: no kernel work. What r2 reads is `docs/output.md`.

Standing (both sets scored once after the change of increment 10; the first set once more at the end of increment 11, the same): without shear 27
of 27 and 10 of 10 on each priority. With shear, priority 1 with no case cut 22 of 28
and 11 of 12, cut 26 of 28 and 12 of 12; priorities 2 and 3 at 16 and 25 of 28, 7 and
12 of 12; priority 4 at 18 of 27 and 8 of 12 cut. The cut totals fell from the finish
because the measure cuts fewer cases (a trace of Response must show the give-up); the
records of increment 8 under today's measure give the same totals.

**What the mark does and does not show** (`python tools/marks.py REFS
SUBS`; `docs/deviations.md`): the record marks the stage where r2c's *copy* of
Response's stage control gives up. On the cases where r2c goes past Response's last
stage (25 development, 15 held-out) that is Response's last stage on 5 and 5, another
stage on 9 and 5, and there is no mark on 11 and 5; and of the 6 development cases where
a trace shows Response refusing a crushing web, r2c ends where Response does on 1,
ends on a crushing web some stages after Response on 2, and goes on on 3; it also ends
on a crushing web on 5 cases where the trace shows something else. On the held-out sets 2 records end that way, and on 2 of
the 3 cases with such a trace r2c goes past. Where to start:

- **Which nodes are uniaxial** (`docs/kernel.md`, "The state code, layer by layer";
  `Shear.code_by_layers`, written, off). **This is the next kernel job.** The binary's scan for web crushing goes layer
  by layer and a crushing node that carries no shear ends the flexural zone. With
  r2c's uniaxial nodes (`Detail.lone`) counted as carrying none, Newbeam at M/V = 4 m
  and Newbeam with two-leg stirrups at 200 mm at M/V = 3 m end exactly where Response
  refuses them, and six other cases end 6 to 16 stages early. Read what `004a7b60`
  stores as a node's shear stress and the whole test at the head of `004a8b20`, and
  hold `Detail.lone` to the Stirrup Stress chart of a section with prestrained
  stirrups.
- **Where r2c's copy does not fail where Response's solve gave up**: item 1 below.

How Response ended each traced case: `python tools/traceend.py read REFS TRACE_DIRS
--list` (the development set's endings are in `tests/oracle/trace-ends.json`, which the
measure reads; a held-out set's are in its archive, `trace-ends.json`, given to the
scorer's runs by `R2C_TRACE_ENDS`). A new development case with shear whose Response
capture ends at 0.8 of its peak or more needs a trace before it can be cut:
`python tools/traceend.py make tests/oracle OUT --inputs FOLDERS --response-dir DIR
--have TRACE_DIRS`, then `read ... --write tests/oracle/trace-ends.json`.

What the opened sets show (`python tools/sources.py` on the scorer's runs, outside the
repository): of 37 view checks outside target at assessed stages with shear, 28 are
inside when r2c is put into Response's own state (the path, not a rule), 7 are not
(five of them the Transverse Average Bond chart at the peak, on the Liping sample under
axial compression, Newbeam with heavy closed stirrups, Newbeam with stirrups at 200 mm,
the column under compression at M/V = 1.5 m and Newbeam under a moment then shear; the
T-beam's steel stress at a crack with material factors, item 8 below; the I-girder's
principal tensile stress at M/V = 4 m), and 2 need the driver.

Tools of the finish: `python tools/opened.py ARCHIVE --set heldout|finish --out FILE`
(a held-out set case by case, into a file outside the repository), `python
tools/gaveup.py REFS SUBS [--traces DIR]` (each condition of the rule that tells where
Response's solve gave up, on the records), `python tools/uncut.py REFS SUBS` (the
totals with no case cut), `python tools/marks.py REFS SUBS` (whether r2c's record marks
Response's last stage where it goes past it), `python tools/carries.py ARCHIVE
VERIFY_OUT` (whether r2c's whole record carries what r2x's whole capture does, chart by
chart and stage by stage), `python tools/firststage.py ARCHIVE VERIFY_OUT` (the values
of every chart at stage 0, the one stage that is the same state in both records), `python tools/same.py BEFORE AFTER --what` (where two runs'
records differ, by header key and section). Rules written and off: `docs/kernel.md`,
"Rules written and off: what was decided for each".

If work on accuracy goes on, in this order:

1. **Stages that do not settle, at a limit.** Newbeam at M/V = 0.5 m left priority 1
   on the development set with the node solve: 35 tries agree with Response's to the
   digits printed; at the 36th stage Response's profile error after 16 passes is 4.39 %
   (refused: the limit is 3 %) and r2c's 2.75 % (kept). Newbeam in US units at
   M/V = 1 ft: 32 tries agree; with `Shear.stale_marks=1` the first try in the shear
   strain fails at once as Response's does, and the next step turns on the gap between
   the last two stages against the base step (0.7 % apart in Response). On Newbeam
   under shear alone every try up to the peak is Response's; at the third step of the
   try after the stage kept unsettled r2c's unbalanced force is 2.6 % off, where
   Response's depth range with stiffness moves as the top fibre cracks in flexure:
   read the range of `00440ea0` at that state. Response's logs with every step's
   stiffness are beside the increment's runs, outside the repository.
2. **What the node solve leaves out** (`docs/kernel.md`, "The transverse solve of a
   node"): the uniaxial routine for a node with next to no shear strain is applied after
   the solve, not in place of it; the transverse clamping term of the step; a hoop's
   strain factor in the stirrups' secant. After the stirrups yield the secant steps
   jump about (the T-beam at M/V = 4 m): at the second step of its failing try r2c's
   unbalanced loads are not yet Response's.
3. **Read and not written** [B `004a80e0`]: Response multiplies the stirrups' average
   stress by the wide-spacing factor; r2c applies it to the reserve at a crack only. It
   matters only where the stirrups' spacing is more than the depth.
4. **Speed with shear** (reported, not a target; no compiled routines). With the node
   solve the solves kept by node are not used and a case takes about twice what it did.
   Exact and not done: keeping a node's solve by its inputs and its start (a kept node
   is solved again when it is asked for from another start); the nodes solved ahead
   (`warm`) would need the starts the splitting will give. `python tools/r2xtimes.py
   compare RUN --list` names the cases over; `python tools/proftime.py NAME` profiles
   one. **Do not edit `src/` while a verify run is going**: `shear.py` is imported by
   each worker when its first case starts, not when the run starts.
5. **The sliver of a depth range** (`Shear.sliver`, written, off): four development
   cases leave priority 1 with it. The origin of heights in `00440ea0`'s last block is
   inferred; read it, and what the step routine does on that range.
6. **The cracking views with shear outside on the development set** are the state, not
   a rule: in Response's state r2c's views are within 1 % (`tools/sources.py`); on two
   (Newbeam with two-leg stirrups at 200 mm and the T-beam, at 2 and 4 m) r2c has no
   stage at Response's last one, through the override.
7. **Steps in width, with shear: what is left after the stirrup ratio on the thin layer**
   (`docs/kernel.md`, "The stirrups' ratio on the thin layer across a step"; found by
   setting the two programs' shear strain side by side down the flange, node by node and
   stage by stage, on igirder-m3v and tbeam-m4v: the flange agreed to a thousandth and
   the two nodes of the thin layer did not). Not checked: a step where the stirrups end;
   whether the binary takes the narrower width or the web's (the two are one on every
   development section); the routine itself was not read (look at what `004a80e0` sums
   over for a node on a layer whose top and bottom widths differ). `python
   tools/sources.py` still lists 12 Transverse Average Bond checks as "not the state":
   its reading of Response's state from the charts may be too coarse at the thin layer;
   look at that before taking them for a rule.
8. **Steel stress at a crack on the T-beam with CSA factors at M/V = 2 m** (the peak):
   Response gives its yielded bottom bars no value, r2c their average stress
   (`docs/kernel.md`, "Which bars show a stress at a crack": the routine leaves by
   `004440d0`, so the concrete's moment is over 1.001 times the capacity moment plus
   2 N m there and not in r2c). Put r2c into Response's state (`tools/diagnose.py`) and
   print the two moments.
9. **With shear: how many steps a solve takes before it stops.** `python tools/rtrace.py
   RECORD --steps --matrix`, then `python tools/stiff.py LOG RECORD`. The 1 % in the
   coupling terms of the stiffness is found (`docs/kernel.md`, "The concrete's stiffness"); what is left on the first
   stages with both rules on is a millionth at the very first step.
10. **Which cases to work on with shear**: `python tools/noise.py score OUT --list` names
   the development cases where Response does not hold to itself; `python
   tools/byprio.py RUN_A RUN_B` the cases a change moved, by priority.
11. **Without shear**, outside priority 2 on the development set: the Cm4 sample under
   axial compression (its ending: a second event between the stage kept after the fall
   and the stage set aside, `docs/kernel.md`, "Two more of those traces in full"), and the
   Transverse Average Bond chart at the last stage of Newbeam with shrinkage under
   moment, where Response's own values scatter (`docs/deviations.md`). Not written in the rupture rule: the change
   of control variable and the half step further on (both in `Shear.run`).
12. **Still to differ without shear in where the stages are** (`python tools/stagesat.py
   VERIFY_OUT --list`): three small first steps where the section is cracked from the
   start (the I-girder under axial tension); what More Detail at its most puts in at the
   start; the column under 600 kN of tension around first cracking; the I-girder under
   500 kN of compression at its 56th stage.
13. **The rules with shear that the state does not explain** (`python tools/sources.py`):
   the stirrups' stress at a crack at nodes that have only just cracked; shear on the
   crack with Tamai tension stiffening; the Transverse Bond chart where a half layer's
   top node has next to no shear strain.
14. **Not yet checked on parity:** the two programs run end to end on the same input.
15. **Newbeam under an axial tension of 300 kN** has no state under its initial load in
   r2c ("no equilibrium under the initial loads"). What Response does was not looked at.
