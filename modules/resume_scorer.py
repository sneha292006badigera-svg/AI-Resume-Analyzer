
def calculate_resume_score(matched_skills, job_skills):

    total_required_skills = len(job_skills)

    if total_required_skills == 0:
        return 0

    matched_count = len(matched_skills)

    score = (matched_count / total_required_skills) * 100

    return round(score, 2)

if __name__ == "__main__":

    matched_skills = ["python", "java", "sql"]

    job_skills = [
        "python",
        "java",
        "sql",
        "react",
        "machine learning"
    ]

    score = calculate_resume_score(
        matched_skills,
        job_skills
    )

    print("Resume Keyword Coverage:", score, "%")
