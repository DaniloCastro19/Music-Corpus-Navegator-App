import PyPDF2
from pathlib import Path
from typing import Union, Optional, IO


def extract_text_from_pdf(pdf_file: Union[Path, IO[bytes]]) -> str:
    try:
        text = ""
        if isinstance(pdf_file, (str, Path)):
            with open(pdf_file, "rb") as file:
                reader = PyPDF2.PdfReader(file)

                for page in reader.pages:
                    text += page.extract_text() or ""

        else:
            reader = PyPDF2.PdfReader(pdf_file)
            for page in reader.pages:
                text += page.extract_text() or ""

    except Exception as read_exception:
        print(f"PDF text extraction error: {read_exception}")
        raise
    return text
