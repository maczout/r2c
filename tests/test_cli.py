"""The command line: exit statuses, record files, options."""

from __future__ import annotations

import pytest

from r2c import cli, inputs, record


def test_solve_writes_a_record(tmp_path, capsys):
    assert cli.main(["solve", "--out", str(tmp_path), "-q"]) == 0
    files = list(tmp_path.glob("*.r2x.txt"))
    assert len(files) == 1
    rec = record.read(files[0])
    assert rec.header["kernel"] == "r2c"
    assert rec.header["increment"] == "0.00,1.00,0.00"
    assert int(rec.header["stage-count"]) > 10
    assert rec.stages() == [int(rec.header["peak-stage"])]


def test_existing_record_is_kept(tmp_path):
    assert cli.main(["solve", "--out", str(tmp_path), "-q"]) == 0
    assert cli.main(["solve", "--out", str(tmp_path), "-q"]) != 0
    assert cli.main(["solve", "--out", str(tmp_path), "-q", "--overwrite"]) == 0


def test_usage_errors(tmp_path):
    with pytest.raises(SystemExit) as e:
        cli.main(["solve", "--units", "furlongs"])
    assert e.value.code == 2
    assert cli.main(["solve", "--report", "--out", str(tmp_path)]) == 2


def test_out_of_scope_input(tmp_path):
    old = tmp_path / "old.rsp"
    old.write_text("// Response-2000 data file\nVer_0.8\n")
    assert cli.main(["solve", str(old), "--out", str(tmp_path), "-q"]) == 3


def test_repeated_attribute_is_read():
    """Response writes a stirrup's area twice in one element."""
    sec = inputs.default_section()
    assert sec.longs and sec.trans
    xml = b"""<?xml version="1.0"?><r3g><r3g_beam>
      <concrete fcp="40" name="c"/><rebar fy="400" name="s"/>
      <sectionSOLID>
        300.0 400.0 "c"
        300.0 0.0
      </sectionSOLID>
      <longreinfx z="50" type="s" A="1000" name="bot"/>
      <transreinfz A="200" type="s" space="200" disttop="350" distbot="50" A="200" name="st"/>
    </r3g_beam></r3g>"""
    parsed = inputs.parse(xml)
    assert parsed.trans[0].area == 200.0


def test_health(capsys):
    assert cli.main(["health"]) == 0
    assert "r2c" in capsys.readouterr().out


SECTION = """<?xml version="1.0"?><r3g><r3g_beam>
  <concrete fcp="40" name="c"/><rebar fy="400" name="s"/>
  <sectionSOLID>
    400.0 300.0
    0.0 300.0 "c"
  </sectionSOLID>
  LAYERS
  <transreinfz A="200" type="s" space="200" disttop="350" distbot="50" name="st"/>
</r3g_beam></r3g>"""
LAYERS = ['<longreinfx z="350" type="s" A="400" name="top"/>',
          '<longreinfx z="51.65" type="s" A="600" name="second"/>',
          '<longreinfx z="50" type="s" A="1000" name="bot"/>']


def test_layer_order_in_the_file_does_not_matter():
    """Response sorts the longitudinal layers by depth when it opens a file, and r2c reads
    them from the bottom up (the brief for 0.9.1, item 2): two files with the same layers
    give the same record, but for the hash of the file."""
    from r2c import run, stages
    recs = []
    for order in ([0, 1, 2], [2, 0, 1], [1, 2, 0]):
        xml = SECTION.replace("LAYERS", "\n  ".join(LAYERS[i] for i in order)).encode()
        assert [l.name for l in inputs.parse(xml).longs] == ["bot", "second", "top"]
        recs.append(record.decode(run.solve(data=xml).record_bytes(stages.ALL)))
    first = recs[0]
    for other in recs[1:]:
        assert other.header["input-sha256"] != first.header["input-sha256"]
        assert {k: v for k, v in other.header.items() if k != "input-sha256"} == \
            {k: v for k, v in first.header.items() if k != "input-sha256"}
        assert other.sections == first.sections


def test_a_record_solved_from_a_file_has_its_hash(tmp_path, capsys):
    """input-sha256 ties a record to its section: always there when r2c is given a file,
    and only then (docs/output.md)."""
    import hashlib
    src = tmp_path / "beam.r2t"
    src.write_text(SECTION.replace("LAYERS", "\n  ".join(LAYERS)))
    assert cli.main(["solve", str(src), "--out", str(tmp_path), "-q"]) == 0
    rec = record.read(tmp_path / "beam.r2x.txt")
    assert rec.header["input-name"] == "beam.r2t"
    assert rec.header["input-sha256"] == hashlib.sha256(src.read_bytes()).hexdigest()
    assert cli.main(["solve", "--out", str(tmp_path), "-q"]) == 0
    assert "input-sha256" not in record.read(tmp_path / "newbeam.r2x.txt").header


def test_progress_lines_away_from_a_terminal(tmp_path, capsys):
    """With standard error not a terminal r2c says where it is, in r2x's worker's forms
    (the brief for 0.9.1, item 3), and standard output carries the record alone."""
    from r2c import progress
    src = tmp_path / "beam.r2t"
    src.write_text(SECTION.replace("LAYERS", "\n  ".join(LAYERS)))
    assert cli.main(["solve", str(src), "--stage", "all", "--views", "all", "--stdout"]) == 0
    got = capsys.readouterr()
    events = [progress.parse(line) for line in got.err.splitlines()]
    kinds = [e.kind for e in events if e is not None]
    assert kinds[0] == "solving" and "solved" in kinds
    assert kinds.index("solved") < kinds.index("stage")
    solved = next(e for e in events if e is not None and e.kind == "solved")
    staged = [e for e in events if e is not None and e.kind == "stage"]
    assert [e.done for e in staged] == list(range(1, solved.count + 1))
    assert all(e.total == solved.count for e in staged)
    assert got.err.splitlines()[-1].startswith("[beam] solved: ")
    assert got.out.startswith("r2x-raw 1")
    # --quiet: nothing
    assert cli.main(["solve", str(src), "--stdout", "-q"]) == 0
    assert capsys.readouterr().err == ""


def test_the_first_stage_has_the_second_shear_stress_line():
    """Response's Shear Stress chart has its second line (line type 2) at the initial load
    of every response, zero without an initial shear; and the second stage of an increment
    of 0,0,0 keeps it and has no envelopes (docs/output.md)."""
    from r2c import run, stages
    rec = record.decode(run.solve(None).record_bytes(stages.ALL))
    first = rec.sections["stage/0/shear_stress"].decode("latin-1")
    assert first.count("Line type : 0") == 1 and first.count("Line type : 2") == 1
    assert "Line type : 2" not in rec.sections["stage/1/shear_stress"].decode("latin-1")
    rec = record.decode(run.solve(None, increment=(0, 0, 0)).record_bytes(stages.ALL))
    assert rec.header["stage-count"] == "2"
    assert "Line type : 2" in rec.sections["stage/1/shear_stress"].decode("latin-1")
    for key in ("shear_strain", "transverse_strain"):
        assert "Line type : 4" in rec.sections[f"stage/0/{key}"].decode("latin-1")
        body = rec.sections[f"stage/1/{key}"].decode("latin-1")
        assert "Line type : 4" not in body and "New Line" not in body
