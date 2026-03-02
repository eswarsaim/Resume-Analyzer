"""
matcher.py — TF-IDF + Cosine Similarity Matching Module
========================================================
Computes a match score between a preprocessed resume and
job description using TF-IDF vectorization and cosine similarity.
"""

from typing import Tuple

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def compute_match_score(resume_text: str, jd_text: str) -> Tuple[float, float]:
    """Compute cosine similarity between resume and JD using TF-IDF.

    Both inputs should already be preprocessed (lowercased, stopwords
    removed, etc.) before being passed to this function.

    Args:
        resume_text: Preprocessed resume text.
        jd_text:     Preprocessed job description text.

    Returns:
        A tuple of (score_percentage, raw_cosine_similarity).
        - score_percentage ranges from 0.0 to 100.0
        - raw_cosine_similarity ranges from 0.0 to 1.0
        Returns (0.0, 0.0) if either input is empty.
    """
    # Guard against empty inputs
    if not resume_text or not resume_text.strip():
        return 0.0, 0.0
    if not jd_text or not jd_text.strip():
        return 0.0, 0.0

    # Create TF-IDF vectors for both documents
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform([resume_text, jd_text])

    # Compute cosine similarity between the two vectors
    similarity_matrix = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
    raw_score = float(similarity_matrix[0][0])

    # Convert to percentage (0–100)
    score_percent = round(raw_score * 100, 2)

    return score_percent, raw_score
