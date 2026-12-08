# r2c: where it stands

For the developer: what exists now and how to work on it. The owner reads
`docs/summary.md`. This page describes the present; what happened is in `docs/log/` and git.

**r2c is r2's default kernel, pinned at `v0.9.1`, and is not developed further for now**
(owner, 2026-12-08). `docs/brief.md` stays the brief for r2c as a whole.

- **The pinned version is 0.9.1** (tag `v0.9.1`, on `main`). What r2 reads is the record,
  `docs/output.md`; a change to anything it fixes would raise the minor version.
- **The limitations accepted at that version are kept as they are**: `docs/deviations.md`.
  Among them: near a flat peak with shear, where a load stage does not settle, the two
  programs keep different states; with shear r2c goes past Response's last stage and its
  mark is unreliable; where Response refuses a crushing web r2c mostly does not see it;
  the prestressed T-beam in kg-cm units that r2c does not solve. Nothing is tuned for them.
- **Findings from r2 arrive in r2's `docs/kernel-notes.md`**, not here. They are the
  material for the kernel's own next work, when the owner opens it.

## What exists

- **`r2c solve`** (`src/r2c/cli.py`): r2x's options, exit statuses and record format
  (r2x-raw 1, all views). Not there: `--report`, `define`, `setup`; `health` prints a
  version line. An input with tension stiffening turned off is refused, as r2x fails on it. Parity with
  r2x is complete except accepted refusals: `docs/parity.md` (against r2x as it was when
  0.9.0 was tagged; r2x's branch `0.9.1` has since added `health --quick`, which r2c has
  not, and `tools/parity.py` run against it says so; the owner's decision, 2026-11-30: no
  `health --quick` in r2c).
- **The kernel** (`src/r2c`, numpy only): the MCFT node with the crack check, Response's
  layering, the solves without shear, shear by the longitudinal stiffness method with
  Response's stiffness rules and its load stage control. Each rule and its source:
  `docs/kernel.md`. With shear a stage is solved by Response's own solve
  (`Shear.own_solve`, with `Shear.parabolic_error`; owner, 2026-11-25), and the owner's
  "carry on" override is a step of its own (`Shear.carry_on`, `run._carries_on`;
  `docs/kernel.md`, "The global solve with shear"): `Result.carried_from` and the
  `carried_from` of a case's verify results say where it took over (0: the whole
  response is r2c's earlier solve's). **Narrowed, and marked in the record** (owner,
  2026-11-27; `docs/kernel.md`, "Where Response's response ends and r2c's goes on"): the
  stage control keeps why each try failed, r2c carries on only where every one of them
  failed numerically (`shear.stop_kind`, `Shear.stop`), and ends as Response does where
  one is a state refused for a crushing web or the two cannot be told apart. The record
  then has `carried-on-stage`, `carried-on-peak-stage`, `carried-on` and a section
  `carried-on/stage` (r2c's copy of Response's solve failed and r2c carried on), or
  `ending` (the copy stopped and r2c did not carry on, and why); `Result.carried_stage`,
  `Result.ending`. The names say what r2c knows, not where Response stops (owner,
  2026-11-27). **The record is r2c's public interface, what r2 builds on from 0.9.0**: `docs/output.md`
  says what is fixed; until 1.0.0 a change to that raises the minor version (0.10.0), and so does an addition. Switches for rules that are written and off are
  listed in `docs/kernel.md` (`Shear.pass_code`, `Analysis.own_stirrup_history`,
  `Shear.stale_marks`, `Shear.sliver`; each decided at the finish: kept, off; and
  `Shear.code_by_layers`, the state code read again in increment 10, off). A node's transverse strain is solved the way the
  program solves it (`Analysis.own_transverse`, since increment 8), where the answer
  depends on where the node starts; what was kept between evaluations for speed (the
  nodes' transverse solves by node, `NodeStore`) is therefore not used with shear. It
  is in `docs/kernel.md` too, and **every development record is held to its hash**
  (`tests/oracle/records.json`, `tools/same.py`; owner, 2026-11-26).
- **The development set**: 182 fixtures in `tests/oracle`, each a capture cut to the stages
  the measure compares: 55 on Newbeam under varied loads, materials, settings and units, the
  T-beam, the column and the I-girder; 52 wider cases since increment 2
  (`tools/scope_cases.py`, group W: Response's sample files under other loads; concrete and
  steel strengths, shapes, reinforcement and loads on the four sections); and 57 since
  increment 4 (group X), of the kinds the held-out scorer reports outside target
  (`tools/heldout.py score --kinds`), 53 of them without shear; all chosen to be like
  the held-out set and never the same; and 18 with shear since increment 8 (group Y): the
  kinds outside priorities 1 and 3 with shear at increment 7's score. 30 more in `tests/oracle/parked`, not run by
  default. Results: `docs/verification-results.md` (generated). Regression limits: the
  first 54 cases' in `tests/test_oracle.py`, the others' generated into
  `tests/oracle/limits.json` (`python tools/limits.py VERIFY_OUT --write`).
- **The held-out set**: `heldout/` (the frozen manifest and the totals), built and scored by
  `tools/heldout.py`. See "The held-out rule" in `CLAUDE.md` before touching anything.
  **The second set, for the finish** (`heldout/finish-manifest.json`, 22 cases, frozen
  2026-11-25) was built the same way with `--set finish` and scored at the
  finish, and once more after the owner's change of 2026-11-27 (`heldout/finish-totals.json`, `heldout/finish-repeatability.json`).
- **Known deviations**: `docs/deviations.md`.

## Next

Nothing is planned. When the owner opens kernel work again: start from r2's
`docs/kernel-notes.md`; a new held-out set is needed first (both present sets were opened
case by case at the finish, `docs/assessment.md`, and must not be tuned against as if
unseen). The plan and the list of leads as they stood at 0.9.1 (the crushing-web refusal
rule first, `Shear.code_by_layers`, written and off) are in `docs/history.md`, "The
status page's plan as it stood at 0.9.1"; the increments are in `docs/log/`.

## How to run things

FOLDERS below is every folder inputs are found in: Response's own, r2x's `tests/reference`,
and the two folders of derived inputs in the development archive (`scope-inputs`,
`define-inputs`). The machine's actual paths are not recorded in the repository.

- Tests: `pytest` (fast; the cases without shear), `pytest -m "slow and not parked"` (with
  shear), `pytest -m parked`. They test this tree's `src` (`pyproject.toml`), not an r2c
  installed in the environment: r2 pins a copy there, and before 0.9.1 `pytest` found
  that copy first. Inputs come from `R2C_RESPONSE_DIR`, `R2C_DEFINE_DIR`,
  `R2C_SCOPE_DIR`; cases whose input is missing are skipped.
- Which development cases are outside a priority, and on what: `python tools/priority.py
  RESULTS [--priority N] [--views]`. The ones nearest the target: `python tools/margins.py
  RESULTS`. Whose stages are not at Response's control values: `python tools/stagesat.py
  VERIFY_OUT [--list]`.
- Development results: `python tools/verify.py tests/oracle --inputs FOLDERS --out OUT
  --jobs N`, then `python tools/report.py OUT`. `python tools/changes.py OLD NEW` lists the
  checks that changed side; `python tools/limits.py OUT` holds the regression limits to a
  run without solving again (`--write` adds generated limits for cases that have none);
  `python tools/recompare.py OUT_COPY` compares a run's records again under the measure
  as it is now. `python tools/trial.py OUT --set Class.name=VALUE --only NAMES` runs some
  cases with a switch set differently, without editing the source. `python tools/byprio.py RUN_A RUN_B [...]` lists the cases that change
  side on a priority between runs; `python tools/times.py BEFORE AFTER` r2c's run time
  per case in two runs.
- Response against itself on the held-out inputs, which the threshold is made from:
  `python tools/heldout.py repeat ARCHIVE --response-dir DIR --jobs N [--record]` (needs
  r2x importable; totals only; its captures stay in ARCHIVE/repeat and are not opened).
- Held-out totals: `python tools/heldout.py score ARCHIVE --inputs FOLDERS --jobs N
  [--record LABEL] [--kinds]`, then `python tools/heldout.py summary` (which also writes
  the measured values into the brief). `--kinds` also
  prints the cases outside by section type and loading path, for choosing development
  cases (owner, 2026-11-25).
- A new development case: `python tools/capture.py ARCHIVE --response-dir DIR --add NAME
  INPUT --initial=N,M,V --increment=N,M,V` (needs r2x importable). Derived inputs:
  `tools/variants.py`. What Response does with an input: `tools/probe.py`.
- Speed (owner, 2026-11-26): `python tools/r2xtimes.py measure SCRATCH --response-dir DIR
  --inputs FOLDERS --jobs 6 [--stage peak]` times r2x on every development case into
  `tests/oracle/r2x-times.json` (needs r2x importable; about half an hour for every
  stage); `python tools/r2xtimes.py compare RUN [--list]` sets a verify run's times
  beside it. After a speed change: a full verify run, then `python tools/same.py RUN`
  (every record identical to `tests/oracle/records.json`); `python tools/shadow.py NAMES
  --inputs FOLDERS` does every transverse solve of a case both ways and compares the
  bits; `python tools/proftime.py NAME` profiles one case. After a change of result:
  `python tools/same.py RUN --write`, in the same commit. Time r2c with the number of
  jobs r2x was timed with (6): with 16 or more at once each case takes up to twice as
  long on this kind of machine.
- Diagnosis on a development case: `tools/diagnose.py` (r2c in Response's states),
  `tools/viewlines.py`, `tools/viewmisses.py`, `tools/curves.py`, `tools/sources.py` (state
  or rule?), `tools/startfrom.py`, `tools/flowset.py`, `tools/trace.py`, `tools/tries.py`
  and `tools/rtrace.py` (Response's own tries, read from the running program; with
  `--steps --matrix` the 3 × 3 stiffness and unbalanced loads of every step of its solve).
  `tools/stiff.py LOG RECORD` sets r2c's stiffness beside that, try by try and pass by
  pass, and names the first term that differs.
- How far Response is from itself when an input changes by next to nothing:
  `python tools/noise.py capture OUT ...` then `python tools/noise.py score OUT [--list]`
  (every concrete strength raised by 0.05 %, or `--by PCT`; the development cases with
  shear, or `--flexure`). It says how much of a priority turns on states Response itself
  does not hold to.
- The binary: `tools/decompile.py` shows a routine from a Ghidra project kept outside the
  repository (needs `GHIDRA_HOME`; one call at a time). Its output is never committed.
- Results pages: `tools/dashboard.py` (the front page, "how accurate is r2c?", and
  `details.html`, from the committed JSON and `heldout/totals.json`), `tools/site.py`
  (every branch; run by CI).
- `tools/attic/`: scripts no longer in use.

## The oracle

r2x (`maczout/r2x`, branch `park`) drives Response-2000 1.9.7 under Wine. One capture:

    python -m r2x.worker INPUT OUT --stage all --response-dir RESPONSE_FOLDER [options]

Negative option values need the `=` form (`--initial=-2000,0,0`). An all-stage capture takes
25 to 75 s, and several minutes for a file with many stages. Captures run one at a time in
a Wine prefix; several prefixes run side by side (`--prefix DIR`). Response does not repeat
every case run to run: a few shear cases give another number of stages on another run, so a
capture is the reference, not Response in general.

## Routines of r2k.exe 1.9.7 already located

Addresses as the decompiler shows them. Internal units in the binary: Pa and m; fc′ stored
negative.

| Address | What |
|---|---|
| `004ad9c0`, `004ac960` | concrete stress, tangent |
| `004ac190`, `004af050`, `004aefa0` | concrete set-up, ε0, ft |
| `0046aaa0`, `0046a960` | MCFT node; crack strain, with its lowering by compression |
| `004a7b60` | the node routine for a node with next to no shear strain (uniaxial, no stirrups); the test for it is at the head of `004a8b20` |
| `00569f58` | flag for the lowering by compression; set in `004992b0`, `004b2580` |
| `004aea40`, `004ae630` | steel stress, tangent |
| `004ab4e0` | derived steel properties (rupture strain, tendon yield) |
| `004ae520`, `004ac830` | steel capacity at a crack, concentrated strain |
| `004bc470`, `004bd930` | steel ratio for strain concentration: layers, table for stirrups |
| `004a79d0`, `004a80e0`, `004a8b20` | stirrups, transverse resultant, εy solve |
| `004a9d90`, `004a9be0`, `00434eb0` | section forces and the splitting of layers; the split itself; the base layers |
| `00442e50`, `00442cd0`, `00440c70`, `004409d0` | steel stress at a crack: the routine, its solve for the extra curvature, the bars' moment at an extra curvature, the most the bars can add |
| `00441d80`, `00440400` | flexural crack check: the zones and their capacity moments; the limit profile of a zone (zero where the capacity moment is zero) |
| `004fec60`, `004ff1a0` | bond parameter tables |
| `00424a90`, `00423e50` | cracking strength table |
| `0041e840`, `0041fe20` | shear distribution: calculated profile and profile update; the change of strain along the member |
| `00427cd0`, `0046b940` | condensed stiffness of the nodes; the node's analytic stiffness |
| `004201e0`, `004a8710` | stiffness of bars and of stirrups in that calculation |
| `00424da0`, `004252c0`, `00422570` | assembly of the 3 × 3 system and its right-hand side |
| `00440ea0` | the depth range with stiffness (in the flexural crack check) |
| `00418af0`, `00418860`, `00415e30`, `0041a870` | load stage control: a pass on a stage, its wrapper (step growth, the peak, the end), a new stage and the closing in on an event, the next target |
| `00422de0`, `00419250`, `004162d0` | the control variable, its base step, the change of control variable |
| `00419990`, `00420f20`, `004204b0` | the end of the response; the profile error; the stage's state code |
| `00424c60`, `004276a0`, `00425f10` | the single-state solve; the general solve (with shear, and without shear under a stepped axial strain; its step routine `004267c0` not read); the secant solve without shear under a stepped curvature |
| `0041e1e0`, `00425af0`, `00416730`, `00433c50` | the unbalanced force; the secant's fall-back by halving; the first estimate of a stage; a new stage as a copy of the last |
| `004aaf70`, `00434c80`, `00418fd0`, `004a9030` | a bar's stress in a state (nothing once it ruptures at a crack); the ruptured marks put back from a stage; a stage deleted; the sums over layers and bars |
| `00480590`, `004837e0` | the data of the detail charts (ids under 200; the titles are a table at `00563650`); its caller |
| `0041b1d0`, `0047fcd0`, `00485640`, `00484420` | the envelopes of a stage; transverse bond, its factor, its window |
| `0041e310`, `004b5470`, `004b6a30` | the stirrups' plastic strain table written at acceptance; a table over the depth: a point added, read linearly |
| `0040e9f0` | set-up of another analysis class that steps in the shear strain from the start (taken to be the one for shear alone) |
| `004ac190`, `004ab4e0`, `004fbf70` | concrete set-up (Kf, n), derived steel properties (segmental curve), the steel ratio η of the Hsu models |
| `004f96e0`, `00448d90` | the reader of shape.dat and the outline dialog's width field: the only users of UP and DOWN |
| `004181d0`, `004ff4e0`, `00419ff0` | "cracked" for an event between stages; the cracking strain before it is lowered by compression; whether an event is closed in on |
| `004267c0`, `004688b0`, `00467f20` | the step of the general solve; the 3 × 3 solve by elimination with pivoting, and the 2 × 2 one |
| `004b67e0`, `00426f10`, `0041c060`, `004357d0` | a table's integral by Simpson's rule; the concrete area within the depth that has stiffness; the profile rebuilt from a stage's node strains; the profile of the uncracked section |
| `0043fa20`, `0043f570`, `0043faf0`, `0043e8d0`, `00440100`, `0043f0d0` | crack spacing over the depth: both tables; a layer's term; the longitudinal spacing at a height and its table; the transverse spacing at a height and its table |
| `004440d0`, `00423110` | steel stress at a crack as left during iterations; the shear strain a stage reports |
| `00417d50`, `004ac800` | stages moved up in the table of stages (330 places); a steel's material factor (the prestressing factor above a yield of 750 MPa) |
| `00417290` | a secant stiffness of the section ("error in moment calculation"); not the shear driver it was taken for |
| `004ac960` | the slopes of the compressive stress (and of the tension) that the node's stiffness `0046b940` is built from: closed forms, model by model |
| `004156b0`, `004190a0` | a test of the pass routine under control of the shear strain (an extreme fibre near its cracking strain, from the twelfth pass); a stage put back to the one before after a failed try (strains, the stored depth range, the profile, the ruptured marks) |
| `00418c19`, `00418d68`, `00418e83`, `00418eb2`, `00427aef` | places inside the pass routine and the solve where `tools/rtrace.py` reads the running program: after a pass's solve, update and error; a stage kept; a stage put in between dropped; a try failed; after a step of the solve |
| `004a8b20`, `0046b690`, `004a7fa0`, `004a9d90` | the transverse solve of a node as the program does it: the steps and when they stop; the node's secant stiffness (its second form); the stirrups' part; where a node made by a split starts |
