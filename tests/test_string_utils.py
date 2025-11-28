# tests
from src.string_utils import slugify, normalize_whitespace


def test_slugify_simple():
    assert slugify("Hello World") == "hello-world"


def test_slugify_trims_and_cleans():
    assert slugify("  Python_is  Great! ") == "python-is-great"


# TODO: Use GitHub Copilot to write more tests:
# - multiple punctuation marks
def test_slugify_multiple_punctuation():
    assert slugify("Hello!!! World???") == "hello-world"
# - strings that already look like slugs
def test_slugify_already_slug():
    assert slugify("already-a-slug") == "already-a-slug"
# - strings with numbers
def test_slugify_with_numbers():
    assert slugify("Version 2.0 is out!") == "version-2-0-is-out"
# - empty string and only-special-character strings
def test_slugify_empty_and_special_chars():
    assert slugify("") == ""
    assert slugify("!!!@@@###") == ""   



def test_normalize_whitespace_simple():
    assert normalize_whitespace("Hello   world") == "Hello world"


def test_normalize_whitespace_tabs_and_newlines():
    text = "\tTabs\n  and\nspaces   "
    assert normalize_whitespace(text) == "Tabs and spaces"


# TODO: Ask Copilot for additional tests:
# - leading/trailing spaces
def test_normalize_whitespace_leading_trailing():
    assert normalize_whitespace("   Leading and trailing spaces   ") == "Leading and trailing spaces"
# - strings with only whitespace
def test_normalize_whitespace_only_whitespace():
    assert normalize_whitespace("     \t   \n  ") == ""

# - already-normalized strings
def test_normalize_whitespace_already_normalized():
    assert normalize_whitespace("Already normalized string.") == "Already normalized string."

# - very long strings with mixed whitespace
def test_normalize_whitespace_long_mixed():
    long_text = "This    is a   very long\tstring\nwith  mixed   whitespace.\n\nIt should be normalized properly."
    expected = "This is a very long string with mixed whitespace. It should be normalized properly."
    assert normalize_whitespace(long_text) == expected  

# - multiple spaces between words
def test_normalize_whitespace_multiple_spaces_between_words():
    assert normalize_whitespace("Multiple     spaces    between   words.") == "Multiple spaces between words."  