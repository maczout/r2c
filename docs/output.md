# r2c's output: what a reader may rely on

**What r2 builds on, from r2c 0.9.0; this is the page of 0.9.1, the version r2 pins**
("What changed in 0.9.1" below). This page is r2c's contract with whatever reads
its records (r2 first). It says what is fixed, what is not, how a change to either shows
in the version, and where r2c's record differs from r2x's. The framing is r2x's raw record format, version 1 (`docs/raw-format.md` in
r2x 0.5.0); `src/r2c/record.py` reads and writes it and is r2x's module, standard library
only.

## What r2c writes

One solve gives one record: `NAME.r2x.txt` in the output folder, or the same bytes on
standard output with `--stdout`. Nothing else is written. Progress and messages go to
standard error and are not part of the contract ("Not fixed" says what is there). Exit status: 0 solved, 1 failed, 2 usage
error, 3 input out of scope. A solve that fails or is refused leaves no record (the file
is written under a temporary name and renamed when complete).

## Fixed

**Framing.** First line `r2x-raw 1`. Header lines `key: value`, an empty line, then
sections (`section NAME LENGTH`, LENGTH bytes, CRLF), then `end`. Every line ends in CRLF.
Read a record as bytes.

**Header keys**, in this order. Look them up by name.

| Key | Always | Meaning |
|---|---|---|
| `r2c-version` | yes | the version of r2c that wrote the record. **This key tells r2c's record from r2x's**, which has `r2x-version` instead |
| `kernel` | yes | `r2c` |
| `disclaimer` | yes | r2c's disclaimer, one line |
| `input-name` | yes | the input's file name, or `File > New` with no input (the built-in Newbeam) |
| `input-sha256` | with an input | SHA-256 of the input file's bytes. **Every record solved from a file has it** (`r2c solve FILE`, or `run.solve` given a path or the file's bytes). The one record without it is that of `r2c solve` with no input, the built-in Newbeam, whose `input-name` is `File > New` |
| `units` | yes | `si`, `us` or `kgcm` |
| `factors` | yes | material factors in effect: concrete, steel, prestress; two decimals |
| `initial` | yes | initial load N, M, V in the units in effect; two decimals |
| `increment` | yes | load increment N, M, V; two decimals |
| `more-detail` | yes | the `--more-detail` value, `0` without |
| `views` | yes | detail views in the record, in catalogue order |
| `stage-count` | yes | load stages, numbered 0 to `stage-count` − 1; stage 0 is the initial load |
| `peak-stage` | yes | the stage with the largest load of the whole response, as r2x's key |
| `carried-on-stage` | where it applies | see "r2c's own lines" |
| `carried-on-peak-stage` | with `carried-on-stage` | the peak among stages 0 to `carried-on-stage` |
| `carried-on` | with `carried-on-stage` | what happened, in words |
| `ending` | where it applies | see "r2c's own lines" |
| `detail-stages` | yes | stages with detail-view sections, as numbers and ranges |

r2x's keys about its own machinery (`response-exe-sha256`, `response-files-sha256`,
`response-verified`, `wine-version`, `template-sha256`) are not in r2c's record.

**Sections.** The same names, order and bodies as r2x's:

- `control/KEY`: the control charts over all stages, one row per stage, row *i* being
  stage *i*. Which two (or one) there are follows the increment, as in r2x: `moment_ex`
  and `moment_phi`; `axial_ex` alone; `shear_gxy` with `moment_phi`, `axial_ex` or
  `shear_ex`.
- `stage/N/KEY`: for each stage N of `detail-stages`, every chart of the views in `views`,
  each once, in catalogue order. The 21 keys and their views are those of r2x's format
  page; the catalogue file `src/r2c/views.json` is r2x's own, item for item.
- Each body is text in the form of Response's Copy Chart Data: the same title line, axis
  titles with units, column heading, `Line type` and `New Line` lines, column count and
  printed decimals as Response's export of that chart in those units. Checked on every
  chart of every stage of the 182 development cases (`docs/output-check.md`, generated).

**Deterministic.** The same input, options and version give the same bytes on the same
machine. No timestamps or timings. Across machines a last printed digit may differ.

**With `--stage all`** every stage has its detail views. That is the record r2 should ask
for; without it only the peak stage has them (`--stage` takes r2x's values).

## r2c's own lines

With shear, r2c contains a copy of Response's control of load stages. Where that copy
runs out of tries, the record says what r2c did. These lines say what r2c knows about its
own run. **None of them says where Response-2000 itself stops**: measured against
Response, they sit at Response's last stage on about one case in three of those where
r2c goes past it (README, "Known limitations").

- `carried-on-stage: N`, `carried-on-peak-stage`, `carried-on` and a section
  `carried-on/stage`: after stage N every further try of r2c's copy of Response's solve
  failed numerically and r2c carried on with its own solve. Stages 0 to N are the copy's;
  the stages after N are r2c's own solve's. `peak-stage` is still the peak of the whole
  response. The section holds the stage number (a line `Stage : N`) and, for each
  control chart, a line `Chart : KEY`, that chart's column heading and stage N's row as
  the chart prints it. After More Detail, N is the stage's new number.
- `ending: where r2c's copy of Response-2000's stage control stops: REASON`: the copy ran
  out of tries and r2c did not carry on; the response ends there. The reasons are: a
  state refused for a crushing web; a refusal that cannot be told from a failure of the
  solve; a failure with the load already under 0.8 of the largest; a failure beyond
  which r2c's own solve finds nothing either.
- Neither: the response ended by the tests r2c has of Response's own (a fall of load,
  rupture, crushing), or without shear.

Fixed: the keys, when they are present, the meaning of N, the section's name and
the three kinds of line in it. A reader that takes every section for a chart must skip
`carried-on/stage`; one that looks sections up by name is not affected.

## Not fixed

- **The values.** A later version may compute a different response for the same input.
  What 0.9.0 gives is described in the README ("Known limitations") and measured in
  `docs/verification-results.md`.
- **How many stages there are and where they are.** r2c's stage *i* is not Response's
  stage *i* except at stage 0. A comparison of the two programs should match stages by
  their place on the control curve, not by number (`tools/compare.py` does it that way;
  `docs/measures.md`).
- **How many rows a chart has.** r2c layers the section as Response does, but the rows
  of a profile can differ in number.
- **The wording** of `disclaimer`, of `carried-on` and of the reason after `ending`'s
  fixed lead. Do not parse them.
- **Messages on standard error**, and anything under `tools/`. What is there since
  0.9.1, for a program that wants to show where r2c is: when standard error is not a
  terminal, a line for each step as it happens, in the forms of r2x's worker with r2c's
  name (`src/r2c/progress.py` writes and reads them): `r2c: solving`, then `r2c: solving:
  12 stages` as load stages are kept (the count can fall back while the solve closes in
  on an event, and with shear a stage can take many seconds), `r2c: more detail 1: 80
  stages`, `r2c: solved: 60 stages, peak 56`, `r2c: stage 12 (13/60)` as each stage's
  charts are made, and last the line `[NAME] solved: ... -> stdout (9.1 s)` or the
  reason there is no record. r2x's worker has the long wait in its `stage` lines (it
  reads each stage from Response's windows); r2c has it in `solving`, where the number
  of stages to come is not known. With `--quiet`, errors only.

## Versioning

The record as this page describes it is what r2 builds on from 0.9.0 (owner,
2026-11-27).

- **Before 1.0.0.** A change to anything under "Fixed" raises the minor version: the
  first such change makes 0.10.0. A new header key or a new kind of section is a minor
  version too, and readers ignore keys and sections they do not know. The release notes
  say which of the two a minor version is.
  A record brought to what "Fixed" already says (0.9.1's second line of the Shear Stress
  chart at stage 0: the page fixes a chart's lines as those of Response's export) is a
  correction and a patch version, as a change of values is; so the developer reads the
  rule, and the owner decides (`docs/summary.md`).
- **1.0.0** is reached when r2 is implemented and the owner has signed off validation of
  the test set through it. It is not a statement about this page. At 1.0.0 the page as
  it then stands becomes the interface of r2c 1.x: from there a change to anything
  under "Fixed" needs 2.0.0, and additions stay a minor version.
- **At any version** a change of the framing raises the record format's own number on
  the first line, as in r2x, and a release that changes results says so in its notes.

## What r2x's record carries that r2c's does not

Checked by `python tools/carries.py ARCHIVE VERIFY_OUT`, which sets r2x's whole capture of
each development case beside r2c's whole record, every stage and every chart
(`docs/output-check.md`; no values are compared there). Every header key of r2x's that is
not about its own machinery, every control chart and all 21 detail charts are present at
every stage, with Response's headings, units, lines and number formats, on all 182 cases.
What is left:

- **`--report`** (r2x's page of screenshots of Response's windows) and r2x's `define`
  are not in r2c, by the owner's decision of 2026-11-24. They carry no data.

## What changed in 0.9.1

For a reader of the record. Nothing under "Fixed" changed; three charts were brought to
what it already says (Response's lines), and some values moved.

1. **The Shear Stress chart at stage 0 has Response's second line** (line type 2, the
   stress longitudinal equilibrium asks for), in every record: zero at every node unless
   the initial load has a shear. 0.9.0 wrote one line there. Every record's
   `stage/0/shear_stress` is longer for it and nothing else in a record moved for it.
   (In US units Response's own line is not quite zero there: up to 0.0004 psi on four
   development cases, where r2c's is 0.0000; `docs/deviations.md`.)
2. **Under an initial shear, stage 0 carries the shear.** In 0.9.0 it was the state under
   the initial axial load and moment alone: no shear stress, no shear strain. Its charts
   now show the shear, on both lines of the Shear Stress chart. The later stages of such
   a response move in the last digits (they start from another first stage), and their
   Shear Strain envelopes take in stage 0's.
3. **An increment of 0,0,0**: the second stage's Shear Strain and Transverse Strain charts
   are the profile alone (one line, type 0), as Response's, and its Shear Stress chart
   has the second line.
4. **The order of the longitudinal layers in the input no longer shows in the record.**
   They are read from the bottom up, the order that gives Response's mesh. On the
   development set (*measured*, 182 cases, 0.9.0's records beside 0.9.1's): no record
   without shear moved; of the 78 with shear 46 did, most in the last digits of a few
   charts, four in how many stages they have (with shear a last digit can decide which
   try of a stage is kept). No check of the measure changed side on any case.
5. **`input-sha256`** is as it was: there in every record solved from a file. The table
   above now says so, and when it is absent.
6. **Progress on standard error** when it is not a terminal ("Not fixed"). 0.9.0 wrote
   one line there, at the end.

Neither program's record has what Response shows only as pictures: the cross section, the
crack diagram, the internal forces and the N+M cell of each nine-chart view.
