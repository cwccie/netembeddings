"""Tests for the ConceptRegistry."""

from __future__ import annotations

import pytest

from netembeddings.registry import (
    VALID_CATEGORIES,
    Concept,
    ConceptRegistry,
    build_default_registry,
)


class TestConcept:
    """Tests for the Concept dataclass."""

    def test_create_valid_concept(self) -> None:
        c = Concept(name="BGP", category="protocol", description="Border Gateway Protocol")
        assert c.name == "BGP"
        assert c.category == "protocol"
        assert c.related_terms == []
        assert c.rfc is None

    def test_create_with_all_fields(self) -> None:
        c = Concept(
            name="OSPF",
            category="protocol",
            description="Open Shortest Path First",
            related_terms=["LSA", "area"],
            rfc="RFC 2328",
        )
        assert c.rfc == "RFC 2328"
        assert len(c.related_terms) == 2

    def test_invalid_category_raises(self) -> None:
        with pytest.raises(ValueError, match="Invalid category"):
            Concept(name="Foo", category="invalid", description="Bad")

    def test_all_valid_categories(self) -> None:
        for cat in VALID_CATEGORIES:
            c = Concept(name=f"test-{cat}", category=cat, description="test")
            assert c.category == cat


class TestConceptRegistry:
    """Tests for registry CRUD and search."""

    def test_add_and_get(self, sample_registry: ConceptRegistry) -> None:
        concept = sample_registry.get("BGP")
        assert concept is not None
        assert concept.name == "BGP"

    def test_get_case_insensitive(self, sample_registry: ConceptRegistry) -> None:
        assert sample_registry.get("bgp") is not None
        assert sample_registry.get("Bgp") is not None
        assert sample_registry.get("BGP") is not None

    def test_get_nonexistent_returns_none(self, sample_registry: ConceptRegistry) -> None:
        assert sample_registry.get("NONEXISTENT") is None

    def test_remove_existing(self, sample_registry: ConceptRegistry) -> None:
        initial = len(sample_registry)
        assert sample_registry.remove("BGP") is True
        assert len(sample_registry) == initial - 1
        assert sample_registry.get("BGP") is None

    def test_remove_nonexistent(self, sample_registry: ConceptRegistry) -> None:
        assert sample_registry.remove("NONEXISTENT") is False

    def test_list_all_sorted(self, sample_registry: ConceptRegistry) -> None:
        concepts = sample_registry.list_all()
        names = [c.name for c in concepts]
        assert names == sorted(names, key=str.lower)

    def test_len(self, sample_registry: ConceptRegistry) -> None:
        assert len(sample_registry) == 5

    def test_contains(self, sample_registry: ConceptRegistry) -> None:
        assert "bgp" in sample_registry
        assert "BGP" in sample_registry
        assert "nonexistent" not in sample_registry

    def test_by_category_protocol(self, sample_registry: ConceptRegistry) -> None:
        protocols = sample_registry.by_category("protocol")
        assert len(protocols) == 2
        assert all(c.category == "protocol" for c in protocols)

    def test_by_category_technology(self, sample_registry: ConceptRegistry) -> None:
        techs = sample_registry.by_category("technology")
        assert len(techs) == 2

    def test_by_category_command(self, sample_registry: ConceptRegistry) -> None:
        cmds = sample_registry.by_category("command")
        assert len(cmds) == 1
        assert cmds[0].name == "show ip route"

    def test_by_category_invalid_raises(self, sample_registry: ConceptRegistry) -> None:
        with pytest.raises(ValueError, match="Invalid category"):
            sample_registry.by_category("invalid")

    def test_search_exact_name(self, sample_registry: ConceptRegistry) -> None:
        results = sample_registry.search("BGP")
        assert len(results) > 0
        assert results[0].name == "BGP"

    def test_search_partial_name(self, sample_registry: ConceptRegistry) -> None:
        results = sample_registry.search("OSP")
        assert any(c.name == "OSPF" for c in results)

    def test_search_description_term(self, sample_registry: ConceptRegistry) -> None:
        results = sample_registry.search("routing")
        names = [c.name for c in results]
        assert "BGP" in names or "OSPF" in names or "show ip route" in names

    def test_search_related_term(self, sample_registry: ConceptRegistry) -> None:
        results = sample_registry.search("eBGP")
        assert any(c.name == "BGP" for c in results)

    def test_search_no_match(self, sample_registry: ConceptRegistry) -> None:
        results = sample_registry.search("xyznonexistent")
        assert len(results) == 0

    def test_search_empty_query(self, sample_registry: ConceptRegistry) -> None:
        results = sample_registry.search("")
        # Empty string is in every string, so should return everything
        assert len(results) > 0

    def test_add_overwrites_duplicate(self) -> None:
        reg = ConceptRegistry()
        reg.add(Concept(name="BGP", category="protocol", description="Original"))
        reg.add(Concept(name="BGP", category="protocol", description="Updated"))
        assert reg.get("BGP") is not None
        assert reg.get("BGP").description == "Updated"
        assert len(reg) == 1


class TestDefaultRegistry:
    """Tests for the pre-built default registry."""

    def test_default_has_at_least_50_concepts(self) -> None:
        reg = build_default_registry()
        assert len(reg) >= 50

    def test_default_has_multiple_categories(self) -> None:
        reg = build_default_registry()
        categories = {c.category for c in reg.list_all()}
        assert "protocol" in categories
        assert "technology" in categories
        assert "command" in categories

    def test_default_bgp_has_rfc(self) -> None:
        reg = build_default_registry()
        bgp = reg.get("BGP")
        assert bgp is not None
        assert bgp.rfc is not None
