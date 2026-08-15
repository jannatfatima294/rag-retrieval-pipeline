from pathlib import Path
import pymupdf


class DocumentIngestor:

    def load_documents(self, folder_path):
        """
        Load all supported documents from a folder.

        Returns:
            List of dictionaries containing text and metadata.
        """

        documents = []

        folder = Path(folder_path)

        for file in folder.iterdir():

            if file.suffix.lower() == ".pdf":
                documents.extend(self._read_pdf(file))

            elif file.suffix.lower() == ".txt":
                documents.append(self._read_txt(file))

            elif file.suffix.lower() == ".md":
                documents.append(self._read_md(file))

        return documents

    def _read_pdf(self, pdf_path):

        pdf = pymupdf.open(pdf_path)

        pages = []

        for page_number, page in enumerate(pdf):

            text = page.get_text()

            pages.append(
                {
                    "text": text,
                    "metadata": {
                        "document": pdf_path.name,
                        "page": page_number + 1,
                        "section": None,
                        "source": str(pdf_path)
                    }
                }
            )

        return pages

    def _read_txt(self, txt_path):

        with open(txt_path, "r", encoding="utf-8") as f:
            text = f.read()

        return {
            "text": text,
            "metadata": {
                "document": txt_path.name,
                "page": 1,
                "section": None,
                "source": str(txt_path)
            }
        }

    def _read_md(self, md_path):

        with open(md_path, "r", encoding="utf-8") as f:
            text = f.read()

        return {
            "text": text,
            "metadata": {
                "document": md_path.name,
                "page": 1,
                "section": None,
                "source": str(md_path)
            }
        }