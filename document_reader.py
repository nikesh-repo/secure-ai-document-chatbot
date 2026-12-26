
from pypdf import PdfReader
from io import BytesIO


def extract_text(pdf_file):

    reader = PdfReader(BytesIO(pdf_file))

    full_text = ""

    for page_number, page in enumerate(reader.pages):

        text = page.extract_text()

        if text:
            full_text += text + "\n"

    return full_text


def split_text(text, chunk_size=500, overlap=50):

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks
