from analyzer import analyze_resume

resume_text = """
Experienced in Python, Machine Learning, Pandas, NumPy,
Deep Learning and Data Analysis.
"""

result = analyze_resume(resume_text, "Data Scientist")

print("Match Score:", result["match_score"])
print("ATS Score:", result["ats_score"])
print("Found Skills:", result["found_skills"])
print("Missing Skills:", result["missing_skills"])
print("Suggestions:", result["suggestions"])