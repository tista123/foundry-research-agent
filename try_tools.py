import json

from agent.tools import (
    search_arxiv,
    search_wikipedia,
    search_hackernews
)


tools = [
    search_arxiv,
    search_wikipedia,
    search_hackernews
]

for research_tool in tools:

    print(f"\nTesting: {research_tool.name}\n")

    results = research_tool.invoke({
        "query": "artificial intelligence"
    })

    print(
        json.dumps(
            results,
            indent=4,
            ensure_ascii=False
        )
    )