
from modules.skill_extractor import extract_skills


def match_skills(resume_text, job_description):

    # Extract skills from resume
    resume_skills = set(extract_skills(resume_text))

    # Extract skills from job description
    job_skills = set(extract_skills(job_description))

    # Find matching skills
    matched_skills = resume_skills.intersection(job_skills)

    # Find missing skills
    missing_skills = job_skills - resume_skills

    # Find additional skills
    additional_skills = resume_skills - job_skills

    return {
        "resume_skills": sorted(resume_skills),
        "job_skills": sorted(job_skills),
        "matched_skills": sorted(matched_skills),
        "missing_skills": sorted(missing_skills),
        "additional_skills": sorted(additional_skills)
    }

if __name__ == "__main__":

    resume = """
    I know Python, Java, HTML, CSS, SQL and Git.
    """

    job_description = """
    We require Python, Java, React, SQL and Machine Learning.
    """

    result = match_skills(resume, job_description)

    print("Resume Skills:", result["resume_skills"])
    print("Job Skills:", result["job_skills"])
    print("Matched Skills:", result["matched_skills"])
    print("Missing Skills:", result["missing_skills"])
    print("Additional Skills:", result["additional_skills"])
