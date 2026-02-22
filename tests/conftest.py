"""Shared fixtures for netembeddings tests."""

from __future__ import annotations

import numpy as np
import pytest

from netembeddings.embeddings import EmbeddingStore
from netembeddings.generator import TFIDFGenerator
from netembeddings.registry import Concept, ConceptRegistry


@pytest.fixture
def sample_registry() -> ConceptRegistry:
    """A small registry with a handful of concepts for testing."""
    reg = ConceptRegistry()
    reg.add(Concept(
        name="BGP",
        category="protocol",
        description="Border Gateway Protocol for inter-domain routing",
        related_terms=["AS-path", "eBGP", "iBGP"],
        rfc="RFC 4271",
    ))
    reg.add(Concept(
        name="OSPF",
        category="protocol",
        description="Open Shortest Path First link-state routing protocol",
        related_terms=["LSA", "area", "SPF"],
        rfc="RFC 2328",
    ))
    reg.add(Concept(
        name="VXLAN",
        category="technology",
        description="Virtual Extensible LAN overlay encapsulation",
        related_terms=["VTEP", "VNI", "overlay"],
        rfc="RFC 7348",
    ))
    reg.add(Concept(
        name="show ip route",
        category="command",
        description="Displays the IP routing table on Cisco IOS devices",
        related_terms=["routing table", "next-hop"],
    ))
    reg.add(Concept(
        name="ACL",
        category="technology",
        description="Access Control List for filtering network traffic",
        related_terms=["permit", "deny", "firewall"],
    ))
    return reg


@pytest.fixture
def sample_store() -> EmbeddingStore:
    """An embedding store with pre-computed test vectors."""
    store = EmbeddingStore(dimension=8)
    rng = np.random.RandomState(42)

    store.add("BGP", rng.randn(8))
    store.add("OSPF", rng.randn(8))
    store.add("VXLAN", rng.randn(8))
    store.add("ACL", rng.randn(8))
    store.add("NAT", rng.randn(8))

    return store


@pytest.fixture
def fitted_generator() -> TFIDFGenerator:
    """A TF-IDF generator fitted on networking descriptions."""
    corpus = [
        "Border Gateway Protocol for inter-domain routing between autonomous systems",
        "Open Shortest Path First link-state interior gateway protocol",
        "Virtual Extensible LAN overlay network encapsulation technology",
        "Access Control List for filtering and securing network traffic",
        "Network Address Translation maps private to public IP addresses",
        "Hot Standby Router Protocol provides first-hop gateway redundancy",
        "Simple Network Management Protocol for monitoring network devices",
        "Spanning Tree Protocol prevents Layer 2 broadcast loops",
    ]
    gen = TFIDFGenerator(output_dim=64)
    gen.fit(corpus)
    return gen
