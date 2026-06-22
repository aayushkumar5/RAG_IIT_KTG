from pathlib import Path

from pypdf import PdfReader


class PdfDocumentLoader:
    def __init__(self, pdf_path):
        self.pdf_path = Path(pdf_path)

    def load(self):
        if not self.pdf_path.is_file():
            raise FileNotFoundError(f"PDF document not found: {self.pdf_path}")

        reader = PdfReader(str(self.pdf_path))
        documents = []
        for page_number, page in enumerate(reader.pages, start=1):
            text = (page.extract_text() or "").strip()
            if text:
                documents.append(
                    {
                        "text": text,
                        "metadata": {
                            "page": page_number,
                            "source": self.pdf_path.name,
                        },
                    }
                )

        if not documents:
            raise ValueError(f"No extractable text found in PDF: {self.pdf_path}")
        return documents
