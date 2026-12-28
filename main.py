from langchain_core.messages import HumanMessage
from agent.graph import graph


question = input("Enter your research question: ")

initial_state = {
    "messages": [
        HumanMessage(content=question)
    ],
    "question": question,
    "sub_questions": [],
    "sources": [],
    "notes": [],
    "gaps": [],
    "iteration": 0,
    "final_report": "",
    "passages":{},
}

result = graph.invoke(
    initial_state,
    config={"recursion_limit": 20}
)

print("\n" + "=" * 60)

print("FINAL RESEARCH REPORT")

print("=" * 60)

print(result["final_report"])

print("\nResearch Statistics:")

print(
    f"Sub-questions: "
    f"{len(result['sub_questions'])}"
)

print(
    f"Sources collected: "
    f"{len(result['sources'])}"
)

print("\nSources:")

for index, source in enumerate(
    result["sources"],
    start=1
):
    print(
        f"{index}. {source['title']}\n"
        f"   {source['url']}"
    )
print(
    f"Validated research notes: "
    f"{len(result['notes'])}"
)

print("\nEvidence-backed notes:")

for index, note in enumerate(
    result["notes"],
    start=1
):

    print(f"\nNote {index}")

    print(f"Claim: {note['claim']}")

    print(f"Quote: {note['quote']}")

    print(f"Source: {note['source_url']}")