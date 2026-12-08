import re

def clean_text(text):
    """Normalize whitespace while preserving paragraph breaks."""

    # Normalize Windows and Mac line endings
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Replace spaces and tabs, but preserve newlines
    text = re.sub(r"[ \t]+", " ", text)

    # Remove spaces immediately before and after newlines
    text = re.sub(r" *\n *", "\n", text)

    # Preserve paragraph breaks, but remove excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()