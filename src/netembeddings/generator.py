"""Embedding generators — TF-IDF based fallback for offline/local use."""

from __future__ import annotations

import logging
import math
import re
from abc import ABC, abstractmethod
from collections import Counter
from typing import Dict, List, Optional

import numpy as np

logger = logging.getLogger(__name__)


class EmbeddingGenerator(ABC):
    """Abstract base class for embedding generators."""

    @abstractmethod
    def generate(self, text: str) -> np.ndarray:
        """Generate an embedding vector for the given text.

        Args:
            text: Input text to embed.

        Returns:
            Embedding vector as a numpy array.
        """
        ...

    @abstractmethod
    def dimension(self) -> int:
        """Return the output vector dimension."""
        ...


class TFIDFGenerator(EmbeddingGenerator):
    """Generate embeddings using TF-IDF vectorization.

    Pure numpy implementation — no sklearn required. Uses term frequencies
    weighted by inverse document frequency to create sparse-then-projected
    embedding vectors. Suitable as a fallback when no API-based embeddings
    are available.

    Usage:
        1. Call ``fit(corpus)`` with a list of document strings to build vocabulary.
        2. Call ``generate(text)`` to produce a fixed-dimension vector for any text.
    """

    def __init__(self, output_dim: int = 128, max_vocab: int = 5000) -> None:
        """Initialize the TF-IDF generator.

        Args:
            output_dim: Dimension of the output embedding vectors.
            max_vocab: Maximum vocabulary size.
        """
        self._output_dim = output_dim
        self._max_vocab = max_vocab
        self._vocab: Dict[str, int] = {}
        self._idf: Optional[np.ndarray] = None
        self._projection: Optional[np.ndarray] = None
        self._fitted = False
        logger.debug(
            "TFIDFGenerator initialized (output_dim=%d, max_vocab=%d)",
            output_dim,
            max_vocab,
        )

    @property
    def dimension(self) -> int:  # type: ignore[override]
        """Return the output vector dimension."""
        return self._output_dim

    @property
    def is_fitted(self) -> bool:
        """Return True if the generator has been fitted on a corpus."""
        return self._fitted

    @staticmethod
    def _tokenize(text: str) -> List[str]:
        """Simple whitespace + punctuation tokenizer."""
        text = text.lower()
        tokens = re.findall(r"[a-z0-9]+(?:[-./][a-z0-9]+)*", text)
        return tokens

    def fit(self, corpus: List[str]) -> "TFIDFGenerator":
        """Build vocabulary and IDF weights from a corpus.

        Args:
            corpus: List of document strings.

        Returns:
            self (for chaining).
        """
        if not corpus:
            raise ValueError("Cannot fit on empty corpus")

        n_docs = len(corpus)
        doc_freq: Counter = Counter()
        all_tokens: Counter = Counter()

        tokenized_docs: List[List[str]] = []
        for doc in corpus:
            tokens = self._tokenize(doc)
            tokenized_docs.append(tokens)
            all_tokens.update(tokens)
            unique_tokens = set(tokens)
            doc_freq.update(unique_tokens)

        # Build vocabulary from most common terms
        most_common = all_tokens.most_common(self._max_vocab)
        self._vocab = {term: idx for idx, (term, _) in enumerate(most_common)}
        vocab_size = len(self._vocab)

        # Compute IDF: log(N / (1 + df)) + 1 (smoothed)
        idf = np.ones(vocab_size, dtype=np.float64)
        for term, idx in self._vocab.items():
            df = doc_freq.get(term, 0)
            idf[idx] = math.log(n_docs / (1 + df)) + 1.0
        self._idf = idf

        # Create random projection matrix (vocab_size -> output_dim)
        # Deterministic seed based on vocab size for reproducibility
        rng = np.random.RandomState(seed=vocab_size)
        self._projection = rng.randn(vocab_size, self._output_dim).astype(np.float64)
        # Normalize columns
        col_norms = np.linalg.norm(self._projection, axis=0)
        col_norms = np.where(col_norms == 0, 1.0, col_norms)
        self._projection /= col_norms

        self._fitted = True
        logger.info("Fitted TFIDFGenerator on %d docs, vocab_size=%d", n_docs, vocab_size)
        return self

    def generate(self, text: str) -> np.ndarray:
        """Generate an embedding vector for the given text.

        Args:
            text: Input text to embed.

        Returns:
            Normalized embedding vector of shape (output_dim,).

        Raises:
            RuntimeError: If the generator has not been fitted.
        """
        if not self._fitted or self._idf is None or self._projection is None:
            raise RuntimeError("Generator must be fitted before generating embeddings")

        tokens = self._tokenize(text)
        if not tokens:
            return np.zeros(self._output_dim, dtype=np.float64)

        # Compute TF
        tf_counts: Counter = Counter(tokens)
        tf_vec = np.zeros(len(self._vocab), dtype=np.float64)
        for token, count in tf_counts.items():
            if token in self._vocab:
                idx = self._vocab[token]
                # Sublinear TF: 1 + log(count)
                tf_vec[idx] = 1.0 + math.log(count)

        # TF-IDF
        tfidf = tf_vec * self._idf

        # Project to output dimension
        embedding = tfidf @ self._projection

        # L2 normalize
        norm = np.linalg.norm(embedding)
        if norm > 0:
            embedding /= norm

        return embedding

    def generate_batch(self, texts: List[str]) -> np.ndarray:
        """Generate embeddings for multiple texts.

        Args:
            texts: List of input strings.

        Returns:
            Matrix of shape (len(texts), output_dim).
        """
        return np.stack([self.generate(t) for t in texts])
