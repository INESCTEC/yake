"""Check that CLI extraction uses the same options as the Python API."""

from click.testing import CliRunner
from tabulate import tabulate

from yake import KeywordExtractor
from yake.cli import keywords


def test_cli_keyword_options():
    text = (
        "Neural models for networks. "
        "Network models learn network representations."
    )
    result = CliRunner().invoke(
        keywords,
        [
            "-ti", text, "-n", "2", "-v",
            "--dedup_func", "jaro",
            "--dedup_lim", "0.75",
            "--window_size", "3",
        ],
    )
    assert result.exit_code == 0, result.output

    extractor = KeywordExtractor(
        n=2, top=10, dedup_func="jaro", dedup_lim=0.75, window_size=3
    )
    expected = tabulate(
        extractor.extract_keywords(text), headers=["keyword", "score"]
    )
    assert result.output.strip() == expected
