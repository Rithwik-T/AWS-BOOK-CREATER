"""
Tests for PrintForge CLI.
"""

from click.testing import CliRunner
from printforge.cli import main

def test_cli_list_templates():
    runner = CliRunner()
    result = runner.invoke(main, ["list-templates"])
    assert result.exit_code == 0
    assert "lined" in result.output
    assert "dotted" in result.output
    assert "diary" in result.output
    assert "wordsearch" in result.output

def test_cli_list_sizes():
    runner = CliRunner()
    result = runner.invoke(main, ["list-sizes"])
    assert result.exit_code == 0
    assert "6x9" in result.output
    assert "8.5x11" in result.output

def test_cli_build_help():
    runner = CliRunner()
    result = runner.invoke(main, ["build", "--help"])
    assert result.exit_code == 0
    assert "--template" in result.output
    assert "--size" in result.output
