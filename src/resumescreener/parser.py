"""Extract plain text from uploaded CV files."""

from pathlib import Path


def extract_text(filename: str, data: bytes) -> str:
    """Best-effort text extraction. PDF/DOCX fall back to UTF-8 decode."""
    suffix = Path(filename).suffix.lower()
    if suffix in (".txt", ".md"):
        return data.decode("utf-8", errors="replace")

    # For binary formats we don't ship parsers — treat as text for the demo
    text = data.decode("utf-8", errors="replace")
    if suffix == ".pdf" and not text.strip():
        return f"[pdf placeholder for {filename}]"
    return text
