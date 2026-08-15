from sentence_transformers import SentenceTransformer
from config import EMBEDDING_MODEL

class Embedder:

    def __init__(self):

        print("Loading embedding model...")

        self.model = SentenceTransformer(
            EMBEDDING_MODEL
                           )

        print("Model loaded successfully!")

    def embed_chunks(self, chunks):

        texts = [
            chunk["text"]
            for chunk in chunks
        ]

        embeddings = self.model.encode(
            texts,
            show_progress_bar=True
        )

        return embeddings

    def embed_query(self, query):

     embedding = self.model.encode(query)

     return embedding