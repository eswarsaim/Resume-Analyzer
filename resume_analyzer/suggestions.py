"""
suggestions.py — Feedback & Suggestion Generator
=================================================
Generates actionable improvement suggestions based on
the match score and detected skill gaps.
"""

from typing import List, Tuple


def get_match_category(score: float) -> Tuple[str, str, str]:
    """Classify the match score into a human-readable category.

    Args:
        score: Match percentage (0–100).

    Returns:
        A tuple of (category_label, emoji, color) for UI display.
    """
    if score >= 75:
        return "🟢 Strong Match", "🎯", "#00c853"
    elif score >= 50:
        return "🟡 Moderate Match", "⚡", "#ffab00"
    else:
        return "🔴 Needs Improvement", "🔧", "#ff1744"


def generate_feedback(score: float, missing_skills: List[str]) -> List[str]:
    """Generate a list of actionable suggestions for the candidate.

    The suggestions are context-aware — they vary based on the
    score bracket and the specific missing skills.

    Args:
        score:          Match percentage (0–100).
        missing_skills: List of skill names missing from the resume.

    Returns:
        List of suggestion strings.
    """
    suggestions: List[str] = []

    # ----- Score-based feedback -----
    if score >= 75:
        suggestions.append(
            "✅ Your resume is a strong match for this role. "
            "Focus on tailoring your summary and achievements to stand out."
        )
        suggestions.append(
            "💡 Quantify your accomplishments (e.g., 'Improved model "
            "accuracy by 12%') to make an even stronger impression."
        )
    elif score >= 50:
        suggestions.append(
            "⚠️ Moderate match detected. Your resume covers some key areas "
            "but could benefit from additional role-specific keywords."
        )
        suggestions.append(
            "📝 Rewrite your experience bullets to mirror the language "
            "used in the job description."
        )
        suggestions.append(
            "🎓 Consider adding relevant certifications or coursework "
            "to boost your profile."
        )
    else:
        suggestions.append(
            "🔴 Low match — your resume needs significant updates to "
            "align with this job description."
        )
        suggestions.append(
            "📋 Carefully review the job requirements and restructure "
            "your resume around them."
        )
        suggestions.append(
            "🛠️ Build portfolio projects that demonstrate the required "
            "skills listed in the JD."
        )
        suggestions.append(
            "📖 Take online courses or earn certifications in the "
            "missing skill areas."
        )

    # ----- Skill-gap-based feedback -----
    if missing_skills:
        skill_list = ", ".join(missing_skills)
        suggestions.append(
            f"🔍 Missing skills detected: **{skill_list}**. "
            "Add projects or experience related to these."
        )
        suggestions.append(
            "🏷️ Ensure these keywords appear naturally in your "
            "resume's skills section and project descriptions."
        )

        if len(missing_skills) >= 4:
            suggestions.append(
                "📌 You're missing several key skills. Prioritize "
                "the top 2–3 and build demonstrable experience in those first."
            )
    else:
        suggestions.append(
            "🎉 No key skill gaps found! Your skills section aligns "
            "well with the job requirements."
        )

    return suggestions
