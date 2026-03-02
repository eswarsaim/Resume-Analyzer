"""
skills.py — Skill Gap Detection Module
=======================================
Maintains a predefined list of in-demand skills and detects
which required skills (from the JD) are missing in the resume.
"""

from typing import List, Set

# ----------------------------------------------------------------
# Predefined skill set — extend this list as needed.
# All skills are stored in lowercase for case-insensitive matching.
# ----------------------------------------------------------------
SKILL_SET: List[str] = [
    "python",
    "sql",
    "machine learning",
    "deep learning",
    "nlp",
    "natural language processing",
    "pandas",
    "numpy",
    "statistics",
    "tensorflow",
    "pytorch",
    "keras",
    "power bi",
    "tableau",
    "docker",
    "kubernetes",
    "aws",
    "azure",
    "gcp",
    "git",
    "java",
    "javascript",
    "react",
    "node js",
    "flask",
    "django",
    "fastapi",
    "spark",
    "hadoop",
    "data visualization",
    "excel",
    "r programming",
    "scikit learn",
    "computer vision",
    "data engineering",
    "etl",
    "api",
    "rest api",
    "agile",
    "scrum",
    "ci cd",
    "linux",
]


def extract_skills_from_text(text: str) -> Set[str]:
    """Find which skills from SKILL_SET appear in the given text.

    Uses substring matching on lowercased text. Multi-word skills
    (e.g. "machine learning") are matched as phrases.

    Args:
        text: Cleaned / raw text to search within.

    Returns:
        A set of matched skill strings.
    """
    if not text:
        return set()

    lowered = text.lower()
    found: Set[str] = set()

    for skill in SKILL_SET:
        if skill in lowered:
            found.add(skill)

    return found


def detect_skill_gap(resume_text: str, jd_text: str) -> List[str]:
    """Identify skills required by the JD that are absent from the resume.

    Args:
        resume_text: Preprocessed (or raw) resume text.
        jd_text:     Preprocessed (or raw) job description text.

    Returns:
        Sorted list of missing skill names.
    """
    jd_skills = extract_skills_from_text(jd_text)
    resume_skills = extract_skills_from_text(resume_text)

    # Skills in JD but NOT in resume
    missing = sorted(jd_skills - resume_skills)
    return missing


def get_matched_skills(resume_text: str, jd_text: str) -> List[str]:
    """Identify skills that appear in BOTH the resume and the JD.

    Args:
        resume_text: Preprocessed (or raw) resume text.
        jd_text:     Preprocessed (or raw) job description text.

    Returns:
        Sorted list of matched skill names.
    """
    jd_skills = extract_skills_from_text(jd_text)
    resume_skills = extract_skills_from_text(resume_text)

    matched = sorted(jd_skills & resume_skills)
    return matched
