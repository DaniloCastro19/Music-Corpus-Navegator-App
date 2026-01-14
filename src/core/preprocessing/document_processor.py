from pathlib import Path
from typing import Union, Optional, IO
from core.preprocessing.pdf_processor import extract_text_from_pdf
from core.preprocessing.clean_text import clean_text

# All document path MUST BE a raw path. This is to avoid problems with path recognition.


def process_document(file_source: Union[Path, IO[bytes]], ext: str) -> Optional[str]:
    """
    Process a document by a path or an object file-like (IO[bytes])
    return a text processed (string) or None in error case
    """

    try:

        text = ""
        if ext == ".pdf":
            if isinstance(file_source, Path):
                text = extract_text_from_pdf(file_source)
            else:
                text = extract_text_from_pdf(file_source)

        elif ext == ".txt":
            if isinstance(file_source, Path):
                with open(file_source, "r", encoding="utf-8") as file:
                    text = file.read()
            else:
                content = file_source.read()
                text = content.decode("utf-8")
        else:

            raise ValueError("File format not supported")

        preporcessed_text = clean_text(text)

        return preporcessed_text

    except Exception as file_processing_error:
        print(f"Document processing error: {file_processing_error}")
        return None


def chunk_text(text: str, max_lenght: int = 256) -> list[str]:
    words = text.split()
    chunks: list[str] = []
    current_chunk: list[str] = []

    for word in words:

        candidate = " ".join(current_chunk + [word])

        if len(candidate) > max_lenght:

            if current_chunk:
                chunks.append(" ".join(current_chunk))

            current_chunk = [word]
        else:
            current_chunk.append(word)

    if current_chunk:
        chunks.append(" ".join(current_chunk))

    return chunks
