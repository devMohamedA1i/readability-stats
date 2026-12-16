import json

from doc_readability_stats import analyse_text, count_syllables
from doc_readability_stats.cli import main

SIMPLE = "The cat sat. The dog ran fast. Birds sing in the morning light."
COMPLEX = (
    "The unprecedented institutionalization of bureaucratic methodologies "
    "necessitates comprehensive re-evaluation. "
    "Furthermore, interdisciplinary considerations complicate implementation."
)


def test_syllables_and_simple_text():
    assert count_syllables("cat") == 1
    assert count_syllables("beautiful") == 3
    report = analyse_text(SIMPLE)
    assert report["words"] >= 10
    assert report["flesch_reading_ease"] > 70
    assert report["flesch_kincaid_grade"] < 6


def test_complex_text_scores_harder():
    simple = analyse_text(SIMPLE)
    complex_report = analyse_text(COMPLEX)
    assert complex_report["flesch_kincaid_grade"] > simple["flesch_kincaid_grade"]
    assert complex_report["gunning_fog"] > simple["gunning_fog"]


def test_cli(tmp_path, capsys):
    doc = tmp_path / "doc.md"
    doc.write_text(SIMPLE)
    assert main([str(doc), "--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload[0]["words"] >= 10
