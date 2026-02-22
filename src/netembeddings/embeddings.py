"""Embedding store for pre-computed networking concept vectors."""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Union

import numpy as np

logger = logging.getLogger(__name__)


class EmbeddingStore:
    """Store, retrieve, and search pre-computed embedding vectors.

    All vector operations use numpy — no external vector database required.
    """

    def __init__(self, dimension: Optional[int] = None) -> None:
        self._vectors: Dict[str, np.ndarray] = {}
        self._dimension: Optional[int] = dimension
        logger.debug("EmbeddingStore initialized (dimension=%s)", dimension)

    @property
    def dimension(self) -> Optional[int]:
        """Return the vector dimension, inferred from first added vector if not set."""
        return self._dimension

    @property
    def size(self) -> int:
        """Return the number of stored embeddings."""
        return len(self._vectors)

    def add(self, concept_id: str, vector: Union[np.ndarray, List[float]]) -> None:
        """Add or update an embedding for a concept.

        Args:
            concept_id: Unique identifier for the concept.
            vector: Embedding vector as numpy array or list of floats.

        Raises:
            ValueError: If vector dimension doesn't match the store's dimension.
        """
        vec = np.asarray(vector, dtype=np.float64)
        if vec.ndim != 1:
            raise ValueError(f"Expected 1-D vector, got shape {vec.shape}")

        if self._dimension is None:
            self._dimension = vec.shape[0]
            logger.debug("Store dimension set to %d", self._dimension)
        elif vec.shape[0] != self._dimension:
            raise ValueError(
                f"Dimension mismatch: expected {self._dimension}, got {vec.shape[0]}"
            )

        self._vectors[concept_id] = vec
        logger.debug("Stored embedding for '%s' (dim=%d)", concept_id, vec.shape[0])

    def get(self, concept_id: str) -> Optional[np.ndarray]:
        """Retrieve the embedding vector for a concept.

        Returns:
            The numpy array, or None if not found.
        """
        return self._vectors.get(concept_id)

    def remove(self, concept_id: str) -> bool:
        """Remove an embedding. Returns True if found and removed."""
        if concept_id in self._vectors:
            del self._vectors[concept_id]
            return True
        return False

    def list_ids(self) -> List[str]:
        """Return all stored concept IDs."""
        return sorted(self._vectors.keys())

    def search(
        self,
        query_vector: Union[np.ndarray, List[float]],
        top_k: int = 5,
    ) -> List[Tuple[str, float]]:
        """Find the most similar concepts to a query vector using cosine similarity.

        Args:
            query_vector: The query embedding.
            top_k: Number of results to return.

        Returns:
            List of (concept_id, similarity_score) tuples, descending by score.
        """
        if not self._vectors:
            return []

        query = np.asarray(query_vector, dtype=np.float64)
        if query.ndim != 1:
            raise ValueError(f"Expected 1-D query vector, got shape {query.shape}")

        query_norm = np.linalg.norm(query)
        if query_norm == 0:
            logger.warning("Zero-norm query vector — returning empty results")
            return []

        ids = list(self._vectors.keys())
        matrix = np.stack([self._vectors[cid] for cid in ids])

        # Cosine similarity: dot(q, v) / (||q|| * ||v||)
        norms = np.linalg.norm(matrix, axis=1)
        # Avoid division by zero
        safe_norms = np.where(norms == 0, 1.0, norms)
        similarities = matrix.dot(query) / (safe_norms * query_norm)

        # Sort descending
        top_indices = np.argsort(similarities)[::-1][:top_k]
        results = [(ids[i], float(similarities[i])) for i in top_indices]
        return results

    def save(self, path: Union[str, Path]) -> None:
        """Persist embeddings to a .npz file.

        Args:
            path: File path for the .npz archive.
        """
        path = Path(path)
        if not self._vectors:
            logger.warning("No embeddings to save")
            return

        ids = sorted(self._vectors.keys())
        matrix = np.stack([self._vectors[cid] for cid in ids])

        np.savez(
            path,
            ids=np.array(ids),
            vectors=matrix,
        )
        logger.info("Saved %d embeddings to %s", len(ids), path)

    @classmethod
    def load(cls, path: Union[str, Path]) -> "EmbeddingStore":
        """Load embeddings from a .npz file.

        Args:
            path: File path to the .npz archive.

        Returns:
            A new EmbeddingStore populated with the loaded vectors.
        """
        path = Path(path)
        data = np.load(path, allow_pickle=False)
        ids = data["ids"]
        vectors = data["vectors"]

        store = cls(dimension=vectors.shape[1] if len(vectors) > 0 else None)
        for cid, vec in zip(ids, vectors):
            store._vectors[str(cid)] = vec.astype(np.float64)

        if store._dimension is None and len(vectors) > 0:
            store._dimension = vectors.shape[1]

        logger.info("Loaded %d embeddings from %s (dim=%s)", len(ids), path, store._dimension)
        return store

    def __len__(self) -> int:
        return len(self._vectors)

    def __contains__(self, concept_id: str) -> bool:
        return concept_id in self._vectors
