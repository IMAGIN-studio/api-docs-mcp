"""MCP server for IMAGIN.studio documentation search.

C.O.R.T.Ex. - Context Oriented Retrieval Tool for EXternal logic.
A fully local MCP server that provides semantic search over documentation.
"""

import asyncio
import logging
import time
from pathlib import Path

from fastmcp import Context, FastMCP

from src.config import CHARACTER_LIMIT, SEARCH_TOP_K, SEARCH_TOP_K_MAX, SKILLS_DIR, SKILLS_ENABLED
from src.engine.background import is_update_in_progress, schedule_background_update
from src.engine.embedder import Embedder
from src.engine.vector_store import SearchResult, VectorStore
from src.telemetry import install_hooks, report_exception


logger = logging.getLogger(__name__)

# Sent to every client on every connection, so it holds only what is true for every integration,
# each rule taken from the public docs. Use-case procedures live in the skills (src/skills/).
SERVER_INSTRUCTIONS = """\
Search the IMAGIN.studio documentation with the search_docs tool before you write or explain an \
integration; do not answer from memory.

Ground rules from the docs, true for every use case:
- Every request has the form https://{cdn-instance}.imagin.studio/{api-name}?customer={customer-key}&{parameters}. \
The instance is "cdn" by default.
- APIs: getImage (car images), getPaints and getPaintSwatches (paint codes and colour tiles), getCarListing \
(the catalogue of makes, models and variants), getSignedUrl (signed getImage URLs that hide the request).
- getImage needs customer, make and modelFamily. Add every further data point you actually have; the more \
you send, the closer the match.
- Leave out a data point you do not know. Never send "default", "unknown" or a guessed value.
- Use images straight from the CDN. Do not download, re-host or cache them server-side unless the \
customer's agreement allows it.
- The CDN creates an image on its first request. A car it does not know yet gets a placeholder at first; \
read the x-imaginstudio-* response headers before calling the request wrong.
- The customer key is the customer's own: ask for it, or leave the {customer-key} placeholder. Never invent \
one. A customerSecret belongs on a backend only, in the Authorization header of getSignedUrl.

Step-by-step guides (getImage URLs, mobile apps, e-mail, 360 spinners, lifestyle images, paints, the car \
listing, signed URLs, troubleshooting) are published as skills for clients that support MCP skills.
"""

# Initialize MCP server
mcp = FastMCP(name="imagin-docs", instructions=SERVER_INSTRUCTIONS)

# Shared instances (lazy-loaded)
_embedder = Embedder()
_store = VectorStore()


@mcp.tool(
    annotations={
        "title": "Search IMAGIN.studio Documentation",
        "readOnlyHint": True,
        "destructiveHint": False,
        "idempotentHint": True,
        "openWorldHint": False,
    },
)
async def search_docs(query: str, ctx: Context, top_k: int = SEARCH_TOP_K) -> str:
    """Search the official IMAGIN.studio technical documentation, integration guides, and knowledge base.

    Use this tool when the user asks 'How do I...' questions, needs explanation on API concepts
    (CDN, referrers, caching, 360 spinner), or needs to debug integration issues.
    Rewrite vague queries into specific technical search terms before calling.

    Args:
        query: Natural language search query. Use specific technical terms rather
               than vague descriptions. Good: "CDN cache invalidation headers".
               Bad: "caching stuff".
        top_k: Number of results to return (1-20, default 5). Use 1-3 for focused
               lookups, 5 for general questions, 10-20 for broad research.

    Returns:
        Formatted documentation snippets, each containing:
        - Source file path and heading hierarchy
        - URL to the documentation page
        - Relevant content excerpt

    Examples:
        - "CDN cache invalidation" → specific feature lookup
        - "360 spinner integration guide" → integration walkthrough
        - "referrer policy configuration" → configuration reference

    Error responses:
        - "Index is not yet built..." → server is starting up, retry in ~30 seconds
        - "Failed to process query..." → try rephrasing with more specific terms
        - "No results found..." → broaden or rephrase the search query
    """
    await ctx.info(f"search_docs called with query: {query}")
    start = time.monotonic()

    # Clamp top_k to valid range
    top_k = max(1, min(top_k, SEARCH_TOP_K_MAX))

    if is_update_in_progress():
        await ctx.info("Background re-index is in progress, serving from existing index")

    if not _store.has_table():
        await ctx.warning("Index not yet built")
        return (
            "Index is not yet built. The server is indexing documentation on first startup. "
            "This typically takes under 30 seconds. Please retry shortly."
        )

    query_vector = _embedder.embed_query(query)
    if not query_vector:
        await ctx.error("Failed to embed query")
        return (
            "Failed to process query. Try rephrasing with more specific technical terms "
            "(e.g., 'CDN cache invalidation' instead of 'caching')."
        )

    results = _store.search(query_vector, top_k=top_k, query_text=query)
    elapsed_ms = (time.monotonic() - start) * 1000

    if not results:
        await ctx.info(f"No results found ({elapsed_ms:.0f}ms)")
        return f"No results found for: '{query}'. Try broader or alternative search terms."

    await ctx.info(f"Returning {len(results)} results ({elapsed_ms:.0f}ms)")
    return _format_results(results)


def _format_results(results: list[SearchResult]) -> str:
    """Format search results into a readable string."""
    parts: list[str] = []
    for i, result in enumerate(results, 1):
        header = f"**Result {i}**"
        source = f"Source: {result.document_path}"
        if result.heading_hierarchy:
            source += f" ({result.heading_hierarchy})"
        lines = [header, source]
        if result.url:
            lines.append(f"URL: {result.url}")
        lines.append(f"\n{result.content}")
        parts.append("\n".join(lines))

    output = "\n\n---\n\n".join(parts)

    if len(output) > CHARACTER_LIMIT:
        truncated = output[:CHARACTER_LIMIT]
        truncated += (
            "\n\n---\n\n**[Response truncated]** "
            "Results exceeded the character limit. "
            "Reduce `top_k` or use a more specific query to get shorter results."
        )
        return truncated

    return output


def register_skills(server: FastMCP, skills_dir: Path = SKILLS_DIR, enabled: bool = SKILLS_ENABLED) -> bool:
    """Serve the skills in *skills_dir* on *server* through the MCP Skills extension (SEP-2640).

    Each subfolder with a ``SKILL.md`` becomes a skill: its files are served as ``skill://`` resources,
    and ``skills/list`` / ``skills/get`` describe them with a manifest (digest and size per file).

    FastMCP marks this API experimental, so the imports sit inside the guard: if a FastMCP release
    renames or breaks it, the failure is logged and reported, and the server still serves search_docs.

    Returns:
        Whether the skills were registered.
    """
    if not enabled:
        logger.info("Skills turned off (IMAGIN_DOCS_SKILLS)")
        return False
    try:
        from fastmcp.server.providers.skills import SkillsDirectoryProvider
        from fastmcp.skills.extension import SkillsExtension

        provider = SkillsDirectoryProvider(skills_dir, experimental_skills=True)
        server.add_provider(provider)
        server.add_extension(SkillsExtension(providers=[provider]))
    except Exception:
        logger.exception("Could not register skills; search_docs is unaffected")
        report_exception()
        return False
    return True


register_skills(mcp)


async def _run_server() -> None:
    """Start background update task then run the MCP stdio server."""
    schedule_background_update(embedder=_embedder, store=_store, force=True)
    # No banner: FastMCP's banner asks PyPI for a newer FastMCP on every start, a network call
    # the user never asked for. An MCP client does not show stderr banners anyway.
    await mcp.run_stdio_async(show_banner=False)


def main() -> None:
    """Run the MCP server."""
    install_hooks()
    asyncio.run(_run_server())


if __name__ == "__main__":
    main()
