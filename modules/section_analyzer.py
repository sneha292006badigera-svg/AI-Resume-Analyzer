
import re


def analyze_sections(resume_text):

    text = resume_text.lower()

    # Detect contact information
    email_found = re.search(
        r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
        resume_text
    )

    phone_found = re.search(
        r"(?:\+?\d{1,3}[-.\s]?)?\d{10}",
        resume_text
    )

    linkedin_found = re.search(
        r"linkedin\.com/",
        text
    )

    sections = {
        "Contact Information": (
            bool(email_found)
            or bool(phone_found)
            or bool(linkedin_found)
        ),

        "Professional Summary": [
            "summary",
            "objective",
            "profile"
        ],

        "Education": [
            "education",
            "qualification",
            "academic"
        ],

        "Skills": [
            "skills",
            "technical skills"
        ],

        "Projects": [
            "projects",
            "project"
        ],

        "Experience": [
            "experience",
            "employment",
            "work history"
        ],

        "Certifications": [
            "certifications",
            "certificates",
            "courses"
        ]
    }

    results = {}

    for section, keywords in sections.items():

        if section == "Contact Information":
            results[section] = keywords

        else:
            results[section] = any(
                keyword in text for keyword in keywords
            )

    return results


if __name__ == "__main__":

    sample_resume = """
    student@gmail.com
    9876543210
    linkedin.com/in/student

    PROFESSIONAL SUMMARY
    EDUCATION
    TECHNICAL SKILLS
    PROJECTS
    CERTIFICATIONS
    """

    results = analyze_sections(sample_resume)

    print("Resume Section Analysis:")

    for section, found in results.items():

        if found:
            print(section, ": Present")
        else:
            print(section, ": Missing")
