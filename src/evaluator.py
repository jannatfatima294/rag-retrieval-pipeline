import json

from embedder import Embedder
from vector_store import VectorStore
from config import TOP_K


def main():

    embedder = Embedder()
    vector_store = VectorStore()

    with open("test_queries.json", "r") as f:
        test_cases = json.load(f)

    correct_top1 = 0
    correct_topk = 0

    print("=" * 80)
    print("RAG Retrieval Evaluation")
    print("=" * 80)

    for test in test_cases:

        question = test["question"]
        expected = test["expected_document"]

        query_embedding = embedder.embed_query(question)

        results = vector_store.search(
            query_embedding,
            top_k=TOP_K
        )

        retrieved_docs = []

        for metadata in results["metadatas"][0]:
            retrieved_docs.append(metadata["document"])

        top1 = retrieved_docs[0]

        if top1 == expected:
            correct_top1 += 1

        if expected in retrieved_docs:
            correct_topk += 1

        print("\nQuestion:")
        print(question)

        print("\nExpected:")
        print(expected)

        print("\nRetrieved:")
        print(retrieved_docs)

        if expected in retrieved_docs:
            print("\nPASS")
        else:
            print("\nFAIL")

        print("-" * 80)

    total = len(test_cases)

    print("\nEvaluation Summary")
    print("=" * 80)

    print(f"Total Questions : {total}")

    print(f"Top-1 Accuracy : {(correct_top1/total)*100:.2f}%")

    print(f"Top-{TOP_K} Accuracy : {(correct_topk/total)*100:.2f}%")

if __name__ == "__main__":
    main()