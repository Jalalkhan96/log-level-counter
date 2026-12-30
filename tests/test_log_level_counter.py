from log_level_counter import count_levels
from log_level_counter.cli import main


def test_counts_each_level():
    lines = [
        "DEBUG starting up",
        "INFO ready",
        "INFO listening on port 8000",
        "WARNING disk almost full",
        "ERROR request failed",
        "CRITICAL shutting down",
    ]
    assert count_levels(lines) == {
        "DEBUG": 1,
        "INFO": 2,
        "WARNING": 1,
        "ERROR": 1,
        "CRITICAL": 1,
    }


def test_aliases_and_case():
    lines = ["warn: low memory", "FATAL: cannot continue"]
    counts = count_levels(lines)
    assert counts["WARNING"] == 1
    assert counts["CRITICAL"] == 1


def test_lines_without_a_level_are_ignored():
    counts = count_levels(["just a message", "", "no level here"])
    assert all(value == 0 for value in counts.values())


def test_first_level_in_a_line_wins():
    counts = count_levels(["ERROR then INFO in one line"])
    assert counts["ERROR"] == 1
    assert counts["INFO"] == 0


def test_level_words_inside_other_words_do_not_count():
    counts = count_levels(["INFORMATIONAL", "ERRORS everywhere"])
    assert all(value == 0 for value in counts.values())


def test_cli_reads_a_file(tmp_path, capsys):
    log = tmp_path / "app.log"
    log.write_text("INFO ok\nERROR bad\nERROR worse\n", encoding="utf-8")
    assert main([str(log)]) == 0
    out = capsys.readouterr().out
    assert "INFO: 1" in out
    assert "ERROR: 2" in out


def test_cli_json(tmp_path, capsys):
    log = tmp_path / "app.log"
    log.write_text("DEBUG x\n", encoding="utf-8")
    assert main([str(log), "--json"]) == 0
    assert '"DEBUG": 1' in capsys.readouterr().out
