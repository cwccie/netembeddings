"""Similarity utilities for networking concept embeddings."""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING, List, Union

import numpy as np

if TYPE_CHECKING:
    from netembeddings.embeddings import EmbeddingStore

logger = logging.getLogger(__name__)


def cosine_similarity(
    a: Union[np.ndarray, List[float]],
    b: Union[np.ndarray, List[float]],
) -> float:
    """Compute cosine similarity between two vectors.

    Args:
        a: First vector.
        b: Second vector.

    Returns:
        Cosine similarity in range [-1, 1].

    Raises:
        ValueError: If vectors have different dimensions.
    """
    va = np.asarray(a, dtype=np.float64)
    vb = np.asarray(b, dtype=np.float64)

    if va.shape != vb.shape:
        raise ValueError(f"Shape mismatch: {va.shape} vs {vb.shape}")

    norm_a = np.linalg.norm(va)
    norm_b = np.linalg.norm(vb)

    if norm_a == 0 or norm_b == 0:
        return 0.0

    return float(np.dot(va, vb) / (norm_a * norm_b))


def batch_cosine(
    query: Union[np.ndarray, List[float]],
    corpus: Union[np.ndarray, List[List[float]]],
) -> np.ndarray:
    """Compute cosine similarity between a query vector and a corpus matrix.

    Args:
        query: Query vector of shape (d,).
        corpus: Corpus matrix of shape (n, d).

    Returns:
        Array of similarity scores of shape (n,).

    Raises:
        ValueError: If dimensions don't match.
    """
    q = np.asarray(query, dtype=np.float64)
    c = np.asarray(corpus, dtype=np.float64)

    if q.ndim != 1:
        raise ValueError(f"Query must be 1-D, got shape {q.shape}")
    if c.ndim != 2:
        raise ValueError(f"Corpus must be 2-D, got shape {c.shape}")
    if q.shape[0] != c.shape[1]:
        raise ValueError(
            f"Dimension mismatch: query has {q.shape[0]}, corpus has {c.shape[1]}"
        )

    q_norm = np.linalg.norm(q)
    if q_norm == 0:
        return np.zeros(c.shape[0])

    c_norms = np.linalg.norm(c, axis=1)
    safe_norms = np.where(c_norms == 0, 1.0, c_norms)

    return c.dot(q) / (safe_norms * q_norm)


def concept_similarity(
    concept_a: str,
    concept_b: str,
    store: "EmbeddingStore",
) -> float:
    """Compute similarity between two named concepts in an embedding store.

    Args:
        concept_a: First concept identifier.
        concept_b: Second concept identifier.
        store: EmbeddingStore containing both concepts.

    Returns:
        Cosine similarity between the concept embeddings.

    Raises:
        KeyError: If either concept is not found in the store.
    """
    vec_a = store.get(concept_a)
    if vec_a is None:
        raise KeyError(f"Concept '{concept_a}' not found in store")

    vec_b = store.get(concept_b)
    if vec_b is None:
        raise KeyError(f"Concept '{concept_b}' not found in store")

    return cosine_similarity(vec_a, vec_b)
