import chromadb
from config import CHROMA_PATH, COLLECTION_NAME

class VectorStore:

    def __init__(self):

        self.client = chromadb.PersistentClient(
            path=CHROMA_PATH
        )

        self.collection_name = COLLECTION_NAME

        self.collection = self.client.get_or_create_collection(
            name=self.collection_name
        )

    def reset_collection(self):
        """
        Delete the existing collection and recreate it.
        Used when rebuilding the database.
        """

        try:
            self.client.delete_collection(self.collection_name)
            print("Existing collection deleted.")
        except Exception:
            print("No existing collection found.")

        self.collection = self.client.get_or_create_collection(
            name=self.collection_name
        )

    def add_documents(self, chunks, embeddings):
        """
        Store chunks, embeddings, and metadata in ChromaDB.
        """

        ids = []
        documents = []
        metadatas = []
        vectors = []

        for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):

            ids.append(str(i))

            documents.append(chunk["text"])

            # Chroma doesn't accept None values
            metadata = {}

            for key, value in chunk["metadata"].items():
                metadata[key] = "" if value is None else value

            metadatas.append(metadata)

            vectors.append(embedding.tolist())

        self.collection.add(
            ids=ids,
            documents=documents,
            metadatas=metadatas,
            embeddings=vectors
        )

        print(f"Stored {len(documents)} chunks in ChromaDB.")

    def search(self, query_embedding, top_k=3):
        """
        Perform semantic similarity search.
        """

        results = self.collection.query(
            query_embeddings=[query_embedding.tolist()],
            n_results=top_k
        )

        return results