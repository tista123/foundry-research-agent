from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)
import os
import numpy as np

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

embedding_client = OpenAI(
    base_url=os.environ["AZURE_OPENAI_ENDPOINT"],
    api_key=os.environ["AZURE_OPENAI_API_KEY"]
)
def retrieve_relevant_chunks(
    question: str,
    text: str,
    top_k: int = 3
) -> list[str]:

    chunks = chunk_text(text)

    if not chunks:
        return []

    # Embed the question and document chunks together
    embeddings = embed_texts(
        [question] + chunks
    )

    question_vector = embeddings[0]

    chunk_vectors = embeddings[1:]

    scores = []

    for index, vector in enumerate(chunk_vectors):

        score = cosine_similarity(
            question_vector,
            vector
        )

        scores.append(
            (index, score)
        )

    scores.sort(
        key=lambda item: item[1],
        reverse=True
    )

    return [
        chunks[index]
        for index, score in scores[:top_k]
    ]

def embed_texts(texts: list[str]) -> np.ndarray:

    if not texts:
        raise ValueError("No text provided for embedding.")

    response = embedding_client.embeddings.create(
        model=os.environ[
            "AZURE_OPENAI_EMBEDDING_DEPLOYMENT"
        ],
        input=texts
    )

    return np.array([
        item.embedding
        for item in response.data
    ])

def cosine_similarity(
    vector_a: np.ndarray,
    vector_b: np.ndarray
) -> float:

    denominator = (
        np.linalg.norm(vector_a)
        * np.linalg.norm(vector_b)
    )

    if denominator == 0:
        return 0.0

    return float(
        np.dot(vector_a, vector_b)
        / denominator
    )
def chunk_text(text: str) -> list[str]:

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150
    )

    return splitter.split_text(text)