from ingestion import DocumentIngestor
from chunker import Chunker
from embedder import Embedder
from vector_store import VectorStore


def main():

    print("Loading documents...")

    ingestor = DocumentIngestor()
    documents = ingestor.load_documents("data/documents")

    print(f"Loaded {len(documents)} documents/pages")

    chunker = Chunker()
    chunks = chunker.create_chunks(documents)

    print(f"Created {len(chunks)} chunks")

    embedder = Embedder()
    embeddings = embedder.embed_chunks(chunks)

    vector_store = VectorStore()

    # Optional during development
    vector_store.reset_collection()

    vector_store.add_documents(chunks, embeddings)

    print("\nDatabase built successfully!")


if __name__ == "__main__":
    main()