# string utils
import re


def slugify(text: str) -> str:
    """
    Convert a string into a URL-friendly slug.

    Rules:
    - Lowercase all characters.
    - Replace any sequence of non-alphanumeric characters with a single hyphen.
    - Strip leading/trailing hyphens.

    Examples:
        "Hello World" -> "hello-world"
        "  Python_is  Great! " -> "python-is-great"
    """
    text = text.lower()
    # Replace non-alphanumeric with hyphen
    text = re.sub(r"[^a-z0-9]+", "-", text)
    # Strip leading/trailing hyphens
    return text.strip("-")


def normalize_whitespace(text: str) -> str:
    """
    Replace any sequence of whitespace with a single space and strip ends.

    Examples:
        "Hello   world" -> "Hello world"
        "\\tTabs\\n and\\nspaces" -> "Tabs and spaces"
    """
    # Replace all whitespace with single space
    collapsed = re.sub(r"\s+", " ", text)
    return collapsed.strip()
