"""CLI smoke tests."""

from __future__ import annotations

from click.testing import CliRunner

from netembeddings.cli import cli


class TestCLI:
    """Smoke tests for the Click CLI."""

    def test_help(self) -> None:
        runner = CliRunner()
        result = runner.invoke(cli, ["--help"])
        assert result.exit_code == 0
        assert "netembeddings" in result.output

    def test_list_all(self) -> None:
        runner = CliRunner()
        result = runner.invoke(cli, ["list"])
        assert result.exit_code == 0
        assert "BGP" in result.output
        assert "OSPF" in result.output

    def test_list_category(self) -> None:
        runner = CliRunner()
        result = runner.invoke(cli, ["list", "--category", "protocol"])
        assert result.exit_code == 0
        assert "protocol" in result.output.lower()

    def test_search(self) -> None:
        runner = CliRunner()
        result = runner.invoke(cli, ["search", "routing"])
        assert result.exit_code == 0
        assert "Text search results" in result.output
        assert "Vector similarity results" in result.output

    def test_search_top_k(self) -> None:
        runner = CliRunner()
        result = runner.invoke(cli, ["search", "BGP", "--top-k", "3"])
        assert result.exit_code == 0

    def test_similar(self) -> None:
        runner = CliRunner()
        result = runner.invoke(cli, ["similar", "BGP"])
        assert result.exit_code == 0
        assert "similar to" in result.output.lower()

    def test_similar_not_found(self) -> None:
        runner = CliRunner()
        result = runner.invoke(cli, ["similar", "ZZZZNOTFOUND"])
        assert result.exit_code != 0

    def test_search_verbose(self) -> None:
        runner = CliRunner()
        result = runner.invoke(cli, ["-v", "search", "MPLS"])
        assert result.exit_code == 0
