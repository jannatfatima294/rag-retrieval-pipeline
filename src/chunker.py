from langchain_text_splitters import RecursiveCharacterTextSplitter
from config import CHUNK_SIZE, CHUNK_OVERLAP

class Chunker:

    def __init__(self):

        self.splitter = RecursiveCharacterTextSplitter(

            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,

            separators=[
                "\n\n",
                "\n",
                ". ",
                " ",
                ""
            ]
        )

    def create_chunks(self, documents):

        chunks = []

        chunk_id = 0

        for document in documents:

            split_text = self.splitter.split_text(
                document["text"]
            )

            for chunk in split_text:

                metadata = document["metadata"].copy()

                metadata["chunk_id"] = chunk_id

                chunks.append(
                    {
                        "text": chunk,
                        "metadata": metadata
                    }
                )

                chunk_id += 1

        return chunks