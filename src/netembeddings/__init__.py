"""netembeddings — Pre-computed vector embeddings for networking concepts."""

from netembeddings.embeddings import EmbeddingStore
from netembeddings.generator import EmbeddingGenerator, TFIDFGenerator
from netembeddings.registry import ConceptRegistry
from netembeddings.similarity import batch_cosine, concept_similarity, cosine_similarity

__version__ = "0.1.0"

__all__ = [
    "ConceptRegistry",
    "EmbeddingStore",
    "EmbeddingGenerator",
    "TFIDFGenerator",
    "cosine_similarity",
    "batch_cosine",
    "concept_similarity",
    "__version__",
]
