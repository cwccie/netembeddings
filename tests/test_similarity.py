"""Tests for similarity utilities."""

from __future__ import annotations

import numpy as np
import pytest

from netembeddings.similarity import batch_cosine, concept_similarity, cosine_similarity


class TestCosineSimilarity:
    """Tests for pairwise cosine similarity."""

    def test_identical_vectors(self) -> None:
        v = np.array([1.0, 2.0, 3.0])
        assert cosine_similarity(v, v) == pytest.approx(1.0)

    def test_opposite_vectors(self) -> None:
        v = np.array([1.0, 0.0, 0.0])
        assert cosine_similarity(v, -v) == pytest.approx(-1.0)

    def test_orthogonal_vectors(self) -> None:
        a = np.array([1.0, 0.0])
        b = np.array([0.0, 1.0])
        assert cosine_similarity(a, b) == pytest.approx(0.0)

    def test_list_input(self) -> None:
        result = cosine_similarity([1.0, 0.0], [1.0, 0.0])
        assert result == pytest.approx(1.0)

    def test_zero_vector_returns_zero(self) -> None:
        assert cosine_similarity(np.zeros(3), np.ones(3)) == 0.0
        assert cosine_similarity(np.ones(3), np.zeros(3)) == 0.0

    def test_shape_mismatch_raises(self) -> None:
        with pytest.raises(ValueError, match="Shape mismatch"):
            cosine_similarity(np.ones(3), np.ones(4))

    def test_result_bounded(self) -> None:
        rng = np.random.RandomState(123)
        for _ in range(100):
            a = rng.randn(32)
            b = rng.randn(32)
            sim = cosine_similarity(a, b)
            assert -1.0 - 1e-6 <= sim <= 1.0 + 1e-6


class TestBatchCosine:
    """Tests for batch cosine similarity."""

    def test_basic_batch(self) -> None:
        query = np.array([1.0, 0.0, 0.0])
        corpus = np.array([
            [1.0, 0.0, 0.0],
            [0.0, 1.0, 0.0],
            [0.0, 0.0, 1.0],
        ])
        scores = batch_cosine(query, corpus)
        assert scores.shape == (3,)
        assert scores[0] == pytest.approx(1.0)
        assert scores[1] == pytest.approx(0.0)
        assert scores[2] == pytest.approx(0.0)

    def test_batch_single_corpus(self) -> None:
        query = np.array([1.0, 1.0])
        corpus = np.array([[1.0, 1.0]])
        scores = batch_cosine(query, corpus)
        assert scores[0] == pytest.approx(1.0)

    def test_batch_zero_query(self) -> None:
        scores = batch_cosine(np.zeros(3), np.ones((5, 3)))
        np.testing.assert_array_equal(scores, np.zeros(5))

    def test_batch_query_not_1d_raises(self) -> None:
        with pytest.raises(ValueError, match="1-D"):
            batch_cosine(np.ones((2, 3)), np.ones((5, 3)))

    def test_batch_corpus_not_2d_raises(self) -> None:
        with pytest.raises(ValueError, match="2-D"):
            batch_cosine(np.ones(3), np.ones(3))

    def test_batch_dimension_mismatch_raises(self) -> None:
        with pytest.raises(ValueError, match="Dimension mismatch"):
            batch_cosine(np.ones(3), np.ones((5, 4)))


class TestConceptSimilarity:
    """Tests for named concept similarity."""

    def test_same_concept(self, sample_store) -> None:
        sim = concept_similarity("BGP", "BGP", sample_store)
        assert sim == pytest.approx(1.0)

    def test_different_concepts(self, sample_store) -> None:
        sim = concept_similarity("BGP", "OSPF", sample_store)
        assert -1.0 <= sim <= 1.0

    def test_missing_concept_a_raises(self, sample_store) -> None:
        with pytest.raises(KeyError, match="MISSING"):
            concept_similarity("MISSING", "BGP", sample_store)

    def test_missing_concept_b_raises(self, sample_store) -> None:
        with pytest.raises(KeyError, match="MISSING"):
            concept_similarity("BGP", "MISSING", sample_store)
