from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from roles import job_roles
import re

# Load BERT model (loads once)
model = SentenceTransformer("all-MiniLM-L6-v2")


def clean_text(text):
    text = re.sub(r'[^a-zA-Z ]', ' ', text)
    return text.lower()


def analyze_resume(resume_text, selected_role):

    # Clean resume text
    resume_text = clean_text(resume_text)

    # Get role details
    role_data = job_roles[selected_role]
    job_description = role_data["description"]
    required_skills = role_data["skills"]

    # -------- BERT Similarity --------
    embeddings = model.encode([resume_text, job_description])
    similarity = cosine_similarity(
        [embeddings[0]], [embeddings[1]]
    )[0][0]

    match_score = round(similarity * 100, 2)

    # -------- ATS Skill Matching --------
    found_skills = []
    missing_skills = []

    for skill in required_skills:
        if skill in resume_text:
            found_skills.append(skill)
        else:
            missing_skills.append(skill)

    ats_score = round(
        (len(found_skills) / len(required_skills)) * 100, 2
    )

    suggestions = []
    if missing_skills:
        suggestions.append(
            "Consider adding these skills: " + ", ".join(missing_skills)
        )

    return {
        "match_score": match_score,
        "ats_score": ats_score,
        "found_skills": found_skills,
        "missing_skills": missing_skills,
        "suggestions": suggestions
    }