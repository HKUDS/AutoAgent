import json
import subprocess
import sys
from pathlib import Path


def score_results(tmp_path, results):
    output_file = tmp_path / "output.jsonl"
    with output_file.open("w") as stream:
        for level, score in results:
            row = {"metadata": {}, "instance": {"Level": level}, "test_result": {"score": score}}
            print(json.dumps(row), file=stream)

    script = Path(__file__).with_name("get_score.py")
    return subprocess.run(
        [sys.executable, str(script), "--file", str(output_file)],
        capture_output=True, text=True,
    )


def test_scores_partial_run_with_missing_levels(tmp_path):
    result = score_results(tmp_path, [("2", True), ("2", False)])
    assert result.returncode == 0, result.stderr
    assert result.stdout.splitlines()[-4:] == [
        "Success rate: 1/2 = 50.0000%",
        "L1 success rate: 0/0 = N/A",
        "L2 success rate: 1/2 = 50.0000%",
        "L3 success rate: 0/0 = N/A",
    ]


def test_preserves_rates_when_all_levels_are_present(tmp_path):
    result = score_results(tmp_path, [("1", False), ("2", True), ("3", True)])
    assert result.returncode == 0, result.stderr
    assert result.stdout.splitlines()[-4:] == [
        "Success rate: 2/3 = 66.6667%",
        "L1 success rate: 0/1 = 0.0000%",
        "L2 success rate: 1/1 = 100.0000%",
        "L3 success rate: 1/1 = 100.0000%",
    ]


def test_empty_run_reports_no_results(tmp_path):
    result = score_results(tmp_path, [])
    assert result.returncode != 0
    assert "no results to score" in result.stderr
