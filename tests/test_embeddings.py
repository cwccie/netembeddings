"""Tests for the EmbeddingStore."""

from __future__ import annotations

import tempfile
from pathlib import Path

import numpy as np
import pytest

from netembeddings.embeddings import EmbeddingStore


class TestEmbeddingStore:
    """Tests for vector storage and retrieval."""

    def test_add_and_get(self, sample_store: EmbeddingStore) -> None:
        vec = sample_store.get("BGP")
        assert vec is not None
        assert vec.shape == (8,)

    def test_add_list_input(self) -> None:
        store = EmbeddingStore()
        store.add("test", [1.0, 2.0, 3.0])
        vec = store.get("test")
        assert vec is not None
        np.testing.assert_array_almost_equal(vec, [1.0, 2.0, 3.0])

    def test_get_nonexistent(self, sample_store: EmbeddingStore) -> None:
        assert sample_store.get("NONEXISTENT") is None

    def test_remove(self, sample_store: EmbeddingStore) -> None:
        assert sample_store.remove("BGP") is True
        assert sample_store.get("BGP") is None
        assert sample_store.remove("BGP") is False

    def test_dimension_auto_detected(self) -> None:
        store = EmbeddingStore()
        assert store.dimension is None
        store.add("test", np.zeros(16))
        assert store.dimension == 16

    def test_dimension_mismatch_raises(self, sample_store: EmbeddingStore) -> None:
        with pytest.raises(ValueError, match="Dimension mismatch"):
            sample_store.add("bad", np.zeros(4))

    def test_non_1d_raises(self) -> None:
        store = EmbeddingStore()
        with pytest.raises(ValueError, match="1-D"):
            store.add("bad", np.zeros((3, 3)))

    def test_size(self, sample_store: EmbeddingStore) -> None:
        assert sample_store.size == 5
        assert len(sample_store) == 5

    def test_contains(self, sample_store: EmbeddingStore) -> None:
        assert "BGP" in sample_store
        assert "MISSING" not in sample_store

    def test_list_ids(self, sample_store: EmbeddingStore) -> None:
        ids = sample_store.list_ids()
        assert sorted(ids) == ids
        assert "BGP" in ids
        assert "OSPF" in ids


class TestEmbeddingSearch:
    """Tests for cosine similarity search."""

    def test_search_returns_results(self, sample_store: EmbeddingStore) -> None:
        query = sample_store.get("BGP")
        results = sample_store.search(query, top_k=3)
        assert len(results) == 3
        # Most similar to itself
        assert results[0][0] == "BGP"
        assert results[0][1] == pytest.approx(1.0, abs=1e-6)

    def test_search_top_k(self, sample_store: EmbeddingStore) -> None:
        query = np.ones(8)
        results = sample_store.search(query, top_k=2)
        assert len(results) == 2

    def test_search_scores_bounded(self, sample_store: EmbeddingStore) -> None:
        query = np.ones(8)
        results = sample_store.search(query, top_k=5)
        for _, score in results:
            assert -1.0 <= score <= 1.0 + 1e-6

    def test_search_empty_store(self) -> None:
        store = EmbeddingStore(dimension=8)
        results = store.search(np.ones(8))
        assert results == []

    def test_search_zero_vector(self, sample_store: EmbeddingStore) -> None:
        results = sample_store.search(np.zeros(8))
        assert results == []

    def test_search_non_1d_raises(self, sample_store: EmbeddingStore) -> None:
        with pytest.raises(ValueError, match="1-D"):
            sample_store.search(np.zeros((2, 8)))


class TestEmbeddingSaveLoad:
    """Tests for persistence roundtrip."""

    def test_save_load_roundtrip(self, sample_store: EmbeddingStore) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "test_embeddings.npz"
            sample_store.save(path)

            loaded = EmbeddingStore.load(path)
            assert loaded.size == sample_store.size
            assert loaded.dimension == sample_store.dimension

            for cid in sample_store.list_ids():
                original = sample_store.get(cid)
                restored = loaded.get(cid)
                assert restored is not None
                np.testing.assert_array_almost_equal(original, restored)

    def test_save_load_preserves_search(self, sample_store: EmbeddingStore) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "test.npz"
            sample_store.save(path)
            loaded = EmbeddingStore.load(path)

            query = sample_store.get("BGP")
            orig_results = sample_store.search(query, top_k=3)
            loaded_results = loaded.search(query, top_k=3)

            assert len(orig_results) == len(loaded_results)
            for (id1, s1), (id2, s2) in zip(orig_results, loaded_results):
                assert id1 == id2
                assert s1 == pytest.approx(s2, abs=1e-6)

    def test_save_empty_store_warns(self) -> None:
        store = EmbeddingStore()
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "empty.npz"
            store.save(path)
            # Should not create file (or create empty one)
            # Just verifying no exception
