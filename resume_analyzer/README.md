# 🎯 ResumeAI — AI Resume–Job Description Matching System

An AI-powered resume screening and candidate feedback tool built with Python and NLP.

![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red?logo=streamlit)
![License](https://img.shields.io/badge/License-MIT-green)

## ✨ Features

- 📄 **PDF Resume Parsing** — Upload any resume in PDF format
- 🔍 **TF-IDF + Cosine Similarity** — Smart matching algorithm
- 📊 **Match Score (0–100%)** — Instant compatibility rating
- 🏷️ **Skill Gap Detection** — Identifies missing skills from 40+ skill bank
- 💡 **Actionable Suggestions** — Context-aware feedback for improvement
- 🎨 **Premium UI** — Glassmorphism dark-themed Streamlit interface

## 🚀 Quick Start

### Local Setup

```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/resume-analyzer.git
cd resume-analyzer

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

### Project Structure

```
resume_analyzer/
├── app.py              # Streamlit UI (main entry point)
├── parser.py           # PDF text extraction (PDFMiner)
├── preprocess.py       # Text cleaning & tokenization (NLTK)
├── matcher.py          # TF-IDF + Cosine Similarity (Scikit-learn)
├── skills.py           # Skill gap detection logic
├── suggestions.py      # Feedback & suggestion generator
├── requirements.txt    # Python dependencies
├── packages.txt        # System dependencies (for Streamlit Cloud)
├── .streamlit/
│   └── config.toml     # Streamlit theme & server config
└── README.md
```

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| UI | Streamlit |
| NLP | NLTK |
| ML | Scikit-learn (TF-IDF) |
| PDF Parsing | PDFMiner.six |
| Language | Python 3.8+ |

## 📊 Match Categories

| Score | Category |
|-------|----------|
| ≥ 75% | 🟢 Strong Match |
| 50–74% | 🟡 Moderate Match |
| < 50% | 🔴 Needs Improvement |

## 📝 How It Works

1. **Upload** your resume (PDF)
2. **Paste** the target job description
3. **Click Analyze** to get:
   - Match score percentage
   - Matched vs missing skills
   - Improvement suggestions

## 📄 License

MIT License — feel free to use and modify.
