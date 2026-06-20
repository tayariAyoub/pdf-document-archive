"""PDF metadata extraction."""
from pathlib import Path
from pypdf import PdfReader

def inspect_pdf(path: str | Path) -> dict[str, object]:
    source = Path(path)
    reader = PdfReader(str(source))
    metadata = reader.metadata or {}
    return {"filename": source.name, "pages": len(reader.pages), "title": metadata.get("/Title", ""), "author": metadata.get("/Author", "")}
