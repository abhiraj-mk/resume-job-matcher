import json
import os

# Skills with all common aliases/variations
SKILLS_MAP = {
    "javascript": ["javascript", "js", "es6"],
    "typescript": ["typescript", "ts"],
    "python": ["python", "python3"],
    "java": ["java"],
    "c++": ["c++", "cpp"],
    "golang": ["golang", "go lang", "gin-gonic"],
    "react": ["react", "react.js", "reactjs", "react native"],
    "node.js": ["node.js", "nodejs", "node js"],
    "express": ["expressjs", "express.js", "express"],
    "vue": ["vue", "vue.js", "quasar"],
    "angular": ["angular"],
    "html": ["html", "html5", "html css js"],
    "css": ["css", "css3"],
    "tailwind": ["tailwind"],
    "bootstrap": ["bootstrap"],
    "flask": ["flask"],
    "django": ["django"],
    "spring": ["spring"],
    "mongodb": ["mongodb", "mongo"],
    "sql": ["sql", "sql-mock"],
    "postgresql": ["postgresql", "postgres"],
    "mysql": ["mysql"],
    "redis": ["redis"],
    "mongoose": ["mongoose", "typegoose"],
    "git": ["git", "github", "gitlab"],
    "linux": ["linux", "gnu/linux"],
    "docker": ["docker"],
    "kubernetes": ["kubernetes"],
    "aws": ["aws"],
    "azure": ["azure"],
    "rest api": ["rest", "restful", "rest api"],
    "jwt": ["jwt"],
    "oauth": ["oauth"],
    "machine learning": ["machine learning"],
    "tensorflow": ["tensorflow"],
    "pytorch": ["pytorch"],
    "pandas": ["pandas"],
    "numpy": ["numpy"],
    "scikit-learn": ["scikit-learn", "sklearn"],
    "nlp": ["nlp"],
    "data analysis": ["data analysis"],
    "agile": ["agile"],
    "scrum": ["scrum"],
    "communication": ["communication"],
    "leadership": ["leadership"],
    "teamwork": ["teamwork"],
    "problem solving": ["problem solving"],
}


def extract_skills(text: str) -> list[str]:
    """Find skills using flexible alias matching."""
    text_lower = text.lower()
    found = []
    for skill, aliases in SKILLS_MAP.items():
        for alias in aliases:
            if alias.lower() in text_lower:
                found.append(skill)
                break
    return found


def missing_skills(user_skills: list[str], job_skills: list[str]) -> list[str]:
    user_set = set(s.lower() for s in user_skills)
    return [s for s in job_skills if s.lower() not in user_set]


def load_jobs() -> list[dict]:
    jobs_path = os.path.join(os.path.dirname(__file__), "jobs.json")
    with open(jobs_path) as f:
        return json.load(f)


def match_jobs(user_skills: list[str]) -> list[dict]:
    jobs = load_jobs()
    results = []
    user_set = set(s.lower() for s in user_skills)

    for job in jobs:
        job_set = set(s.lower() for s in job["skills"])
        matched = user_set & job_set
        score = round(len(matched) / len(job_set) * 100) if job_set else 0

        results.append({
            "role": job["role"],
            "company_type": job.get("company_type", "General"),
            "score": score,
            "matched_skills": sorted(matched),
            "missing_skills": missing_skills(user_skills, job["skills"])
        })

    return sorted(results, key=lambda x: x["score"], reverse=True)
