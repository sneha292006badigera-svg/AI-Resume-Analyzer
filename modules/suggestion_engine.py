
def generate_suggestions(missing_skills, section_results):

    suggestions = []

    # Suggestions for missing skills
    if missing_skills:
        suggestions.append(
            "Consider developing or highlighting these required skills: "
            + ", ".join(missing_skills)
        )

    # Suggestions for missing resume sections
    for section, found in section_results.items():

        if not found:
            suggestions.append(
                f"Consider adding a {section} section to your resume."
            )

    # Default suggestion
    if not suggestions:
        suggestions.append(
            "Your resume covers all the checked skills and sections. "
            "Continue improving your project descriptions and achievements."
        )

    return suggestions

if __name__ == "__main__":

    missing_skills = [
        "react",
        "machine learning"
    ]

    section_results = {
        "Education": True,
        "Skills": True,
        "Projects": True,
        "Experience": False,
        "Certifications": False
    }

    suggestions = generate_suggestions(
        missing_skills,
        section_results
    )

    print("Resume Improvement Suggestions:")

    for suggestion in suggestions:
        print("-", suggestion)
