"""Tests for embedding generators."""

from __future__ import annotations

import numpy as np
import pytest

from netembeddings.generator import TFIDFGenerator


class TestTFIDFGenerator:
    """Tests for the TF-IDF based embedding generator."""

    def test_fit_and_generate(self, fitted_generator: TFIDFGenerator) -> None:
        vec = fitted_generator.generate("BGP routing protocol")
        assert vec.shape == (64,)

    def test_generate_returns_normalized(
        self, fitted_generator: TFIDFGenerator
    ) -> None:
        vec = fitted_generator.generate("network management protocol")
        norm = np.linalg.norm(vec)
        assert norm == pytest.approx(1.0, abs=1e-6)

    def test_generate_empty_text(
        self, fitted_generator: TFIDFGenerator
    ) -> None:
        vec = fitted_generator.generate("")
        assert vec.shape == (64,)
        np.testing.assert_array_equal(vec, np.zeros(64))

    def test_generate_unknown_tokens(
        self, fitted_generator: TFIDFGenerator
    ) -> None:
        vec = fitted_generator.generate("zzzzz qqqqq xxxxx")
        np.testing.assert_array_equal(vec, np.zeros(64))

    def test_generate_before_fit_raises(self) -> None:
        gen = TFIDFGenerator(output_dim=32)
        with pytest.raises(RuntimeError, match="fitted"):
            gen.generate("test")

    def test_fit_empty_corpus_raises(self) -> None:
        gen = TFIDFGenerator()
        with pytest.raises(ValueError, match="empty corpus"):
            gen.fit([])

    def test_dimension_property(self) -> None:
        gen = TFIDFGenerator(output_dim=256)
        assert gen.dimension == 256

    def test_is_fitted_property(self) -> None:
        gen = TFIDFGenerator()
        assert gen.is_fitted is False
        gen.fit(["test document one", "test document two"])
        assert gen.is_fitted is True

    def test_different_texts_different_vectors(
        self, fitted_generator: TFIDFGenerator
    ) -> None:
        bgp_vec = fitted_generator.generate(
            "Border Gateway Protocol routing"
        )
        ospf_vec = fitted_generator.generate(
            "Open Shortest Path First routing protocol"
        )
        nat_vec = fitted_generator.generate(
            "Network Address Translation maps IP addresses"
        )
        assert not np.allclose(bgp_vec, ospf_vec)
        assert not np.allclose(bgp_vec, nat_vec)
        assert not np.allclose(ospf_vec, nat_vec)

    def test_generate_batch(
        self, fitted_generator: TFIDFGenerator
    ) -> None:
        texts = [
            "routing protocol",
            "network management",
            "firewall access control",
        ]
        batch = fitted_generator.generate_batch(texts)
        assert batch.shape == (3, 64)
        for i in range(3):
            single = fitted_generator.generate(texts[i])
            np.testing.assert_array_almost_equal(batch[i], single)

    def test_deterministic(
        self, fitted_generator: TFIDFGenerator
    ) -> None:
        text = "BGP routing between autonomous systems"
        v1 = fitted_generator.generate(text)
        v2 = fitted_generator.generate(text)
        np.testing.assert_array_equal(v1, v2)

    def test_fit_returns_self(self) -> None:
        gen = TFIDFGenerator()
        result = gen.fit(["doc one", "doc two"])
        assert result is gen

    def test_custom_output_dim(self) -> None:
        gen = TFIDFGenerator(output_dim=16)
        gen.fit(["document one", "document two", "document three"])
        vec = gen.generate("document one")
        assert vec.shape == (16,)
