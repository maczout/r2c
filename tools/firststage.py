#!/usr/bin/env python3
"""Is r2c's first stage Response's, chart for chart?

    python tools/firststage.py ARCHIVE VERIFY_OUT [--list] [--case NAME]

Answers the brief for r2c 0.9.1 (item 1): the second line of the Shear Stress chart under
an initial shear is a result nobody had compared, and is to be held to Response's on the
development case that has it. The fixtures are cut to the stages the measure compares,
and stage 0 is seldom one of them; but stage 0, the state under the initial loads, is the
one stage that is the same state in both programs' records whatever comes after. So here
every chart of stage 0 of r2x's whole capture (ARCHIVE/NAME.r2x.txt) is set beside the
same chart of r2c's whole record (VERIFY_OUT/NAME.r2x.txt), for every development case,
with the measure of the detail views as it is (tools/compare.py, compare_views: line by
line in the order drawn, a line r2c has not counted at its full size; inside when within
the printed-precision floor or 5 % of the chart's largest value).

Prints, chart by chart, how many cases are inside; --list names the cases outside and by
how much; --case prints one case's charts. It changes nothing and is no part of the
measures or the totals. Development cases only: it refuses a held-out archive.
"""
from __future__ import annotations

import argparse
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from r2c import record  # noqa: E402
import compare as cmp  # noqa: E402

TARGET = 5.0      # per cent, the owner's tolerance (docs/measures.md)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("archive")
    ap.add_argument("subs")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--case")
    a = ap.parse_args(argv)
    archive, subs = Path(a.archive), Path(a.subs)
    if (archive / "fixtures").is_dir() or (archive / "inputs-src").is_dir():
        print("firststage: this looks like a held-out archive; development cases only",
              file=sys.stderr)
        return 2
    names = sorted(p.name[:-len(".r2x.txt")] for p in (ROOT / "tests" / "oracle").glob("*.r2x.txt"))
    inside, total, out = defaultdict(int), defaultdict(int), defaultdict(list)
    cases = 0
    for name in names:
        if a.case and name != a.case:
            continue
        rp, sp = archive / f"{name}.r2x.txt", subs / f"{name}.r2x.txt"
        if not rp.is_file() or not sp.is_file():
            continue
        ref, sub = record.read(rp), record.read(sp)
        if 0 not in ref.stages() or 0 not in sub.stages():
            continue
        cases += 1
        for row in cmp.compare_views(ref, sub, 0, 0):
            key = row["view"]
            total[key] += 1
            if row.get("missing"):
                out[key].append((name, "missing"))
                continue
            pct = 0.0 if row["max_diff"] <= row["floor"] else row["max_diff_pct"]
            same_lines = row["lines"][0] == row["lines"][1]
            if pct <= TARGET and same_lines:
                inside[key] += 1
            else:
                what = f"{pct:.1f} %" if pct > TARGET else ""
                if not same_lines:
                    what += f" lines {row['lines'][0]} in Response's, {row['lines'][1]} in r2c's"
                out[key].append((name, what.strip()))
            if a.case:
                print(f"  {key}: {pct:.2f} % of {row['ref_max']:g}, lines {row['lines']}")
    print(f"Stage 0 of {cases} development cases, Response's charts beside r2c's "
          f"(inside: within {TARGET:g} % or the printed-precision floor, and the same "
          "number of lines):")
    for key in total:
        print(f"  {key}: {inside[key]} of {total[key]} inside")
        if a.list:
            for name, what in out[key]:
                print(f"      {name}: {what}")
    allin = sum(inside.values())
    print(f"all charts: {allin} of {sum(total.values())} inside")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
