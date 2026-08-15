from embedder import Embedder
from vector_store import VectorStore
from config import TOP_K

def main():

    embedder = Embedder()

    vector_store = VectorStore()

    while True:

        query = input("\nAsk a question (exit to quit): ")

        if query.lower() == "exit":
            break

        query_embedding = embedder.embed_query(query)

        results = vector_store.search(query_embedding, top_k=TOP_K)

        print("\nTop Results\n")

        for i in range(len(results["documents"][0])):

            print("=" * 60)

            print("Distance:", results["distances"][0][i])

            print(results["metadatas"][0][i])

            print()

            print(results["documents"][0][i])

            print()


if __name__ == "__main__":
    main()