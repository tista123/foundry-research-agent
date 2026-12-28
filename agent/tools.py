import arxiv
from langchain_core.tools import tool
import wikipedia

@tool
def search_arxiv(query: str) -> list[dict]:
    """Search arXiv for academic research papers about a topic."""

    client = arxiv.Client()

    search = arxiv.Search(
        query=query,
        max_results=3,
        sort_by=arxiv.SortCriterion.Relevance
    )

    results = []

    for paper in client.results(search):
        results.append({
            "title": paper.title,
            "authors": [author.name for author in paper.authors],
            "summary": paper.summary,
            "url": paper.entry_id,
            "published": paper.published.isoformat(),
            "source": "arxiv"
        })

    return results

@tool
def search_wikipedia(query: str) -> list[dict]:
    """Search Wikipedia for general knowledge, concepts,
    definitions and historical background."""

    titles = wikipedia.search(query, results=3)

    results = []

    for title in titles:
        try:
            page = wikipedia.page(
                title,
                auto_suggest=False
            )

            results.append({
                "title": page.title,
                "summary": page.summary[:2500],
                "url": page.url,
                "source": "wikipedia"
            })

        except (
            wikipedia.exceptions.DisambiguationError,
            wikipedia.exceptions.PageError
        ):
            continue

    return results

import requests

@tool
def search_hackernews(query: str) -> list:
    """Search Hacker News for technology news,
    developer discussions and industry perspectives."""

    url = "https://hn.algolia.com/api/v1/search"

    params = {
        "query": query,
        "tags": "story",
        "hitsPerPage": 3
    }

    response = requests.get(
        url,
        params=params,
        timeout=15
    )

    response.raise_for_status()

    data = response.json()

    results = []

    for item in data.get("hits", []):

        results.append({
            "title": item.get("title"),
            "url": item.get("url") or (
                "https://news.ycombinator.com/item?id="
                + item["objectID"]
            ),
            "author": item.get("author"),
            "points": item.get("points"),
            "published": item.get("created_at"),
            "discussion_url": (
                "https://news.ycombinator.com/item?id="
                + item["objectID"]
            ),
            "source": "hackernews"
        })

    return results