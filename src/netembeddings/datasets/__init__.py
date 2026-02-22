"""Pre-built networking concept datasets."""

from netembeddings.datasets.commands import get_command_concepts
from netembeddings.datasets.protocols import get_protocol_concepts

__all__ = ["get_protocol_concepts", "get_command_concepts"]
