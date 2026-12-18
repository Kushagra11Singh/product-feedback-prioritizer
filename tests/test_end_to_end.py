from feedback_prioritizer.cli import main


def test_full_run_creates_all_outputs(tmp_path):
    exit_code = main(["--out-dir", str(tmp_path)])
    assert exit_code == 0
    assert (tmp_path / "backlog.csv").exists()
    assert (tmp_path / "report.md").exists()
    assert len(list(tmp_path.glob("prd_*.md"))) == 1


def test_prd_contains_real_evidence(tmp_path):
    main(["--out-dir", str(tmp_path)])
    prd = next(tmp_path.glob("prd_*.md")).read_text(encoding="utf-8")
    assert "Auto-generated draft" in prd
    assert "$" not in prd  # every placeholder was filled


def test_missing_input_file_returns_error(tmp_path):
    assert main(["--input", str(tmp_path / "nope.csv"), "--out-dir", str(tmp_path)]) == 1
