"""Command-line interface for netembeddings."""

from __future__ import annotations

import logging
import sys

import click

from netembeddings.embeddings import EmbeddingStore
from netembeddings.generator import TFIDFGenerator
from netembeddings.registry import build_default_registry

logger = logging.getLogger(__name__)


def _build_store() -> tuple:
    """Build a default registry, generator, and embedding store."""
    registry = build_default_registry()
    concepts = registry.list_all()

    # Build corpus from concept descriptions
    corpus = [c.description for c in concepts]

    # Fit TF-IDF generator
    gen = TFIDFGenerator(output_dim=128)
    gen.fit(corpus)

    # Generate and store embeddings
    store = EmbeddingStore(dimension=128)
    for concept in concepts:
        vec = gen.generate(concept.description)
        store.add(concept.name, vec)

    return registry, gen, store


@click.group()
@click.option("-v", "--verbose", is_flag=True, help="Enable debug logging.")
def cli(verbose: bool) -> None:
    """netembeddings — Networking concept embeddings for RAG and similarity search."""
    level = logging.DEBUG if verbose else logging.WARNING
    logging.basicConfig(level=level, format="%(levelname)s: %(message)s", stream=sys.stderr)


@cli.command()
@click.argument("query")
@click.option("--top-k", default=5, show_default=True, help="Number of results.")
def search(query: str, top_k: int) -> None:
    """Search for networking concepts by text query."""
    registry, gen, store = _build_store()

    # Text search in registry
    text_results = registry.search(query)

    # Vector search
    query_vec = gen.generate(query)
    vec_results = store.search(query_vec, top_k=top_k)

    click.echo(f"Text search results for '{query}':")
    for i, concept in enumerate(text_results[:top_k], 1):
        click.echo(f"  {i}. {concept.name} [{concept.category}] — {concept.description[:80]}...")

    click.echo(f"\nVector similarity results for '{query}':")
    for i, (name, score) in enumerate(vec_results, 1):
        click.echo(f"  {i}. {name} (score: {score:.4f})")


@cli.command("list")
@click.option("--category", default=None, help="Filter by category.")
def list_concepts(category: str | None) -> None:
    """List all networking concepts in the registry."""
    registry = build_default_registry()

    if category:
        concepts = registry.by_category(category)
        click.echo(f"Concepts in category '{category}' ({len(concepts)}):")
    else:
        concepts = registry.list_all()
        click.echo(f"All concepts ({len(concepts)}):")

    for concept in concepts:
        rfc_str = f" ({concept.rfc})" if concept.rfc else ""
        click.echo(f"  {concept.name} [{concept.category}]{rfc_str}")


@cli.command()
@click.argument("concept")
@click.option("--top-k", default=5, show_default=True, help="Number of similar concepts.")
def similar(concept: str, top_k: int) -> None:
    """Find concepts similar to a given concept."""
    registry, gen, store = _build_store()

    # Check if concept exists
    found = registry.get(concept)
    if not found:
        # Try text search
        results = registry.search(concept)
        if results:
            found = results[0]
            click.echo(f"Exact match not found. Using closest: '{found.name}'")
        else:
            click.echo(f"Concept '{concept}' not found.", err=True)
            raise SystemExit(1)

    vec = store.get(found.name)
    if vec is None:
        click.echo(f"No embedding found for '{found.name}'.", err=True)
        raise SystemExit(1)

    results = store.search(vec, top_k=top_k + 1)
    click.echo(f"Concepts similar to '{found.name}':")
    rank = 1
    for name, score in results:
        if name == found.name:
            continue
        click.echo(f"  {rank}. {name} (score: {score:.4f})")
        rank += 1
        if rank > top_k:
            break


if __name__ == "__main__":
    cli()
