
def validate_resume_file(uploaded_file):

    if uploaded_file is None:
        return False, "Please upload a resume."

    allowed_extensions = [".pdf", ".docx"]

    file_name = uploaded_file.name.lower()

    if not any(file_name.endswith(ext) for ext in allowed_extensions):
        return False, "Only PDF and DOCX files are supported."

    if uploaded_file.size == 0:
        return False, "The uploaded file is empty."

    return True, "File validation successful."

import re


def validate_resume_content(resume_text):

    text = resume_text.lower()

    if not text.strip():
        return False, "The uploaded document contains no readable text."

    # Check for contact information
    email_found = re.search(
        r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
        resume_text
    )

    phone_found = re.search(
        r"(?:\+?\d{1,3}[-.\s]?)?\d{10}",
        resume_text
    )

    linkedin_found = "linkedin.com/" in text

    contact_found = (
        bool(email_found)
        or bool(phone_found)
        or linkedin_found
    )

    # Check for common resume sections
    resume_sections = [
        ["education", "academic qualification"],
        ["skills", "technical skills"],
        ["experience", "employment", "work history"],
        ["projects", "project"],
        ["professional summary", "career objective", "profile"],
        ["certifications", "certificates"]
    ]

    sections_found = 0

    for section_keywords in resume_sections:

        if any(keyword in text for keyword in section_keywords):
            sections_found += 1

    # Require contact information and at least two resume sections
    if contact_found and sections_found >= 2:
        return True, "Resume content validation successful."

    return False, (
        "This document does not appear to be a resume. "
        "Please upload a proper resume containing contact information "
        "and relevant sections such as Education, Skills, Projects "
        "or Experience."
    )
