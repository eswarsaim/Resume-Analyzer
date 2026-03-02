"""
preprocess.py — Text Cleaning & Tokenization Module
====================================================
Handles all text preprocessing:
  1. Lowercasing
  2. Punctuation removal
  3. Stopword removal
  4. Tokenization
The final output is a cleaned string ready for TF-IDF vectorization.
"""

import re
from typing import List

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# ------------------------------------------------------------------
# Download required NLTK data (runs once; quiet=True suppresses logs)
# ------------------------------------------------------------------
nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)


def clean_text(text: str) -> str:
    """Lowercase the text, strip punctuation, and collapse whitespace.

    Args:
        text: Raw input text.

    Returns:
        Cleaned text string.
    """
    if not text:
        return ""

    # Step 1 — convert to lowercase
    text = text.lower()

    # Step 2 — replace non-alphanumeric chars (keep spaces) with a space
    text = re.sub(r"[^a-z0-9\s]", " ", text)

    # Step 3 — collapse multiple spaces into one and strip edges
    text = re.sub(r"\s+", " ", text).strip()

    return text


def remove_stopwords(tokens: List[str]) -> List[str]:
    """Remove English stopwords from a list of tokens.

    Args:
        tokens: List of word tokens.

    Returns:
        Filtered list with stopwords removed.
    """
    stop_words = set(stopwords.words("english"))
    return [token for token in tokens if token not in stop_words]


def tokenize(text: str) -> List[str]:
    """Tokenize cleaned text and remove stopwords.

    Args:
        text: Pre-cleaned text string.

    Returns:
        List of meaningful tokens.
    """
    if not text:
        return []

    try:
        tokens = word_tokenize(text)
    except LookupError:
        # Fallback: simple whitespace split if NLTK data is unavailable
        tokens = text.split()

    return remove_stopwords(tokens)


def preprocess_text(text: str) -> str:
    """Full preprocessing pipeline: clean → tokenize → rejoin.

    This produces a single string suitable for TF-IDF vectorization.

    Args:
        text: Raw input text (resume or job description).

    Returns:
        Preprocessed text string.
    """
    cleaned = clean_text(text)
    tokens = tokenize(cleaned)
    return " ".join(tokens)
