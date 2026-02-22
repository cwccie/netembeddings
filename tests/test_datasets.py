"""Tests for built-in datasets."""

from __future__ import annotations

from netembeddings.datasets import get_command_concepts, get_protocol_concepts


class TestProtocolDataset:
    """Tests for the protocol concepts dataset."""

    def test_returns_list(self) -> None:
        data = get_protocol_concepts()
        assert isinstance(data, list)

    def test_has_at_least_30(self) -> None:
        data = get_protocol_concepts()
        assert len(data) >= 30

    def test_all_have_required_keys(self) -> None:
        for item in get_protocol_concepts():
            assert "name" in item
            assert "description" in item
            assert "category" in item
            assert item["category"] == "protocol"

    def test_descriptions_nonempty(self) -> None:
        for item in get_protocol_concepts():
            assert len(item["description"]) > 10

    def test_contains_bgp(self) -> None:
        names = [p["name"] for p in get_protocol_concepts()]
        assert "BGP" in names

    def test_contains_ospf(self) -> None:
        names = [p["name"] for p in get_protocol_concepts()]
        assert "OSPF" in names

    def test_contains_tcp(self) -> None:
        names = [p["name"] for p in get_protocol_concepts()]
        assert "TCP" in names


class TestCommandDataset:
    """Tests for the command concepts dataset."""

    def test_returns_list(self) -> None:
        data = get_command_concepts()
        assert isinstance(data, list)

    def test_has_at_least_20(self) -> None:
        data = get_command_concepts()
        assert len(data) >= 20

    def test_all_have_required_keys(self) -> None:
        for item in get_command_concepts():
            assert "name" in item
            assert "description" in item
            assert "category" in item
            assert item["category"] == "command"

    def test_descriptions_nonempty(self) -> None:
        for item in get_command_concepts():
            assert len(item["description"]) > 10

    def test_contains_ping(self) -> None:
        names = [c["name"] for c in get_command_concepts()]
        assert "ping" in names

    def test_contains_traceroute(self) -> None:
        names = [c["name"] for c in get_command_concepts()]
        assert "traceroute" in names

    def test_contains_tcpdump(self) -> None:
        names = [c["name"] for c in get_command_concepts()]
        assert "tcpdump" in names
