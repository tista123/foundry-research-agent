from agent.retrieval import (
    embed_texts,
    cosine_similarity,
    retrieve_relevant_chunks
)


question = "How can AI help nurses with clinical documentation?"

texts = [
    question,
    "AI systems can automate nursing documentation.",
    "Financial markets experienced volatility."
]

vectors = embed_texts(texts)

print("Embedding dimensions:")
print(len(vectors[0]))

print("\nSimilarity scores:")

for index in range(1, len(texts)):

    score = cosine_similarity(
        vectors[0],
        vectors[index]
    )

    print(f"{texts[index]}: {score:.4f}")


document = (
    "AI agents can assist nurses with clinical "
    "documentation and administrative workflows.\n\n"
    + ("Financial markets experienced volatility. " * 60)
    + "\n\n"
    + "Automated clinical documentation requires "
    "human review to ensure patient safety."
)

passages = retrieve_relevant_chunks(
    question,
    document,
    top_k=2
)

print("\nMost relevant passages:")

for passage in passages:
    print(passage)
    print("-" * 40)