"""
Curated starter taxonomy for common data, software, analytics, and business roles.

Importance defaults:
  required = 3 (highest)
  important = 2
  preferred = 1

Job-description language can override the default importance. Extend this file
for the industries and roles you want the analyzer to support.
"""

SKILL_TAXONOMY = {
    "python": {"aliases": ["python", "pandas", "numpy"], "category": "Programming", "default_importance": "required"},
    "r": {"aliases": [r"\br\b", "r programming", "tidyverse", "ggplot2"], "category": "Programming", "default_importance": "important"},
    "sql": {"aliases": ["sql", "postgresql", "mysql", "sqlite", "sql server"], "category": "Data", "default_importance": "required"},
    "machine learning": {"aliases": ["machine learning", "scikit-learn", "sklearn", "xgboost"], "category": "AI/ML", "default_importance": "required"},
    "deep learning": {"aliases": ["deep learning", "pytorch", "tensorflow", "keras"], "category": "AI/ML", "default_importance": "important"},
    "nlp": {"aliases": ["natural language processing", r"\bnlp\b", "spacy", "nltk", "transformers"], "category": "AI/ML", "default_importance": "important"},
    "generative ai": {"aliases": ["generative ai", "llm", "large language model", "prompt engineering", "rag"], "category": "AI/ML", "default_importance": "important"},
    "statistics": {"aliases": ["statistics", "statistical analysis", "hypothesis testing", "regression"], "category": "Analytics", "default_importance": "required"},
    "data visualization": {"aliases": ["tableau", "power bi", "matplotlib", "seaborn", "plotly", "visualization"], "category": "Analytics", "default_importance": "important"},
    "excel": {"aliases": ["excel", "vlookup", "pivot table"], "category": "Business Tools", "default_importance": "important"},
    "cloud": {"aliases": ["aws", "azure", "google cloud", "gcp"], "category": "Cloud", "default_importance": "preferred"},
    "fastapi": {"aliases": ["fastapi"], "category": "Backend", "default_importance": "preferred"},
    "streamlit": {"aliases": ["streamlit"], "category": "Application Development", "default_importance": "preferred"},
    "git": {"aliases": ["git", "github", "version control"], "category": "Developer Tools", "default_importance": "important"},
    "docker": {"aliases": ["docker", "containerization"], "category": "Cloud/DevOps", "default_importance": "preferred"},
    "airflow": {"aliases": ["airflow", "workflow orchestration"], "category": "Data Engineering", "default_importance": "preferred"},
    "spark": {"aliases": ["apache spark", "pyspark"], "category": "Data Engineering", "default_importance": "preferred"},
    "communication": {"aliases": ["communication", "stakeholder", "cross-functional"], "category": "Professional", "default_importance": "important"},
    "project management": {"aliases": ["project management", "agile", "scrum"], "category": "Professional", "default_importance": "preferred"},
    "c++": {"aliases": ["c++"], "category": "Programming", "default_importance": "preferred"},
    "java": {"aliases": ["java"], "category": "Programming", "default_importance": "preferred"},
    "matlab": {"aliases": ["matlab"], "category": "Programming", "default_importance": "preferred"},
    "power bi": {"aliases": ["power bi"], "category": "Analytics", "default_importance": "preferred"},
    "tableau": {"aliases": ["tableau"], "category": "Analytics", "default_importance": "preferred"},
}

IMPORTANCE_WEIGHTS = {"required": 3, "important": 2, "preferred": 1}
IMPORTANCE_PATTERNS = {
    "required": [
        r"\brequired\b", r"\bmust have\b", r"\bmust possess\b",
        r"\bminimum qualification", r"\bessential\b"
    ],
    "preferred": [
        r"\bpreferred\b", r"\bnice to have\b", r"\bbonus\b",
        r"\bideally\b", r"\bplus\b"
    ],
    "important": [
        r"\bstrong knowledge\b", r"\bproficien(?:t|cy)\b",
        r"\bexperience with\b", r"\bfamiliarity with\b"
    ],
}
