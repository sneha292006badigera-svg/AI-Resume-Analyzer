
import streamlit as st

# Import project modules
from modules.resume_parser import (
    extract_text_from_pdf,
    extract_text_from_docx
)

from modules.text_preprocessor import clean_text
from modules.job_matcher import match_skills
from modules.resume_scorer import calculate_resume_score
from modules.section_analyzer import analyze_sections
from modules.suggestion_engine import generate_suggestions

from utils.validators import (
    validate_resume_file,
    validate_resume_content
)

from utils.report_generator import generate_pdf_report

from database.db import (
    initialize_db,
    save_analysis
)


# Initialize database
initialize_db()


# Page configuration
st.title("📄 AI Resume Analyzer")

st.write(
    "Upload your resume and compare it with a job description "
    "to identify matching skills and improvement areas."
)

st.divider()


# Step 1: Upload resume
st.header("1. Upload Your Resume")

uploaded_file = st.file_uploader(
    "Choose your resume",
    type=["pdf", "docx"]
)


# Step 2: Enter job description
st.header("2. Enter Job Description")

job_description = st.text_area(
    "Paste the job description here",
    height=200,
    placeholder="Paste the complete job description..."
)


# Step 3: Analyze button
if st.button("🔍 Analyze Resume", type="primary"):

    if uploaded_file is None:
        st.warning("Please upload your resume.")

    elif not job_description.strip():
        st.warning("Please enter a job description.")

    elif len(job_description.strip().split()) < 10:
        st.warning(
            "The job description is too short. "
            "Please enter at least 10 words for meaningful analysis."
        )

    else:

        try:
            # Validate uploaded resume
            is_valid, validation_message = validate_resume_file(uploaded_file)

            if not is_valid:
                st.error(validation_message)
                st.stop()

            # Extract resume text
            file_name = uploaded_file.name.lower()

            if file_name.endswith(".pdf"):
                resume_text = extract_text_from_pdf(uploaded_file)

            else:
                resume_text = extract_text_from_docx(uploaded_file)

            if not resume_text.strip():
                st.error(
                    "No readable text found in the resume. "
                    "Scanned PDFs are not supported yet."
                )

            else:
                # Validate resume content
                is_valid_content, content_message = validate_resume_content(
                    resume_text
                )

                if not is_valid_content:
                    st.error(content_message)
                    st.stop()

                # Clean resume and job description
                cleaned_resume = clean_text(resume_text)
                cleaned_job = clean_text(job_description)

                # Compare skills
                match_results = match_skills(
                    cleaned_resume,
                    cleaned_job
                )

                # Validate recognized job skills
                if not match_results["job_skills"]:
                    st.warning(
                        "No recognized technical skills were found in the "
                        "job description. Please include skills such as "
                        "Python, Java, SQL, React or Machine Learning."
                    )
                    st.stop()

                # Calculate keyword coverage
                score = calculate_resume_score(
                    match_results["matched_skills"],
                    match_results["job_skills"]
                )

                # Analyze resume sections
                section_results = analyze_sections(resume_text)

                # Generate suggestions
                suggestions = generate_suggestions(
                    match_results["missing_skills"],
                    section_results
                )

                # Save analysis to database
                analysis_id = save_analysis(
                    resume_filename=uploaded_file.name,
                    job_description=job_description,
                    keyword_coverage=score,
                    matched_skills=match_results["matched_skills"],
                    missing_skills=match_results["missing_skills"],
                    additional_skills=match_results["additional_skills"],
                    section_results=section_results,
                    suggestions=suggestions
                )

                st.success(
                    f"Analysis saved successfully! Analysis ID: {analysis_id}"
                )

                # Display results
                st.divider()
                st.header("3. Resume Analysis Results")

                st.metric(
                    "Job Description Keyword Coverage",
                    f"{score}%"
                )

                st.progress(score / 100)

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric(
                        "Matched Skills",
                        len(match_results["matched_skills"])
                    )

                with col2:
                    st.metric(
                        "Missing Skills",
                        len(match_results["missing_skills"])
                    )

                with col3:
                    st.metric(
                        "Additional Skills",
                        len(match_results["additional_skills"])
                    )

                # Skill comparison
                st.divider()
                st.header("4. Skill Comparison")

                skill_col1, skill_col2, skill_col3 = st.columns(3)

                with skill_col1:
                    st.markdown("### ✅ Matched Skills")

                    if match_results["matched_skills"]:
                        for skill in match_results["matched_skills"]:
                            st.success(skill)
                    else:
                        st.info("No matching skills found.")

                with skill_col2:
                    st.markdown("### ❌ Missing Skills")

                    if match_results["missing_skills"]:
                        for skill in match_results["missing_skills"]:
                            st.error(skill)
                    else:
                        st.success("No missing skills!")

                with skill_col3:
                    st.markdown("### ➕ Additional Skills")

                    if match_results["additional_skills"]:
                        for skill in match_results["additional_skills"]:
                            st.info(skill)
                    else:
                        st.info("No additional skills found.")

                # Section analysis
                st.divider()
                st.header("5. Resume Section Analysis")

                present_col, missing_col = st.columns(2)

                with present_col:
                    st.subheader("✅ Present Sections")

                    for section, found in section_results.items():
                        if found:
                            st.success(section)

                with missing_col:
                    st.subheader("⚠️ Missing Sections")

                    for section, found in section_results.items():
                        if not found:
                            st.warning(section)

                # Suggestions
                st.divider()
                st.header("6. Improvement Suggestions")

                for index, suggestion in enumerate(suggestions, start=1):
                    st.info(f"💡 {index}. {suggestion}")

                # PDF report generation
                st.divider()
                st.header("7. Download Your Report")

                pdf_report = generate_pdf_report(
                    resume_filename=uploaded_file.name,
                    job_description=job_description,
                    keyword_coverage=score,
                    matched_skills=match_results["matched_skills"],
                    missing_skills=match_results["missing_skills"],
                    additional_skills=match_results["additional_skills"],
                    section_results=section_results,
                    suggestions=suggestions
                )

                st.download_button(
                    label="📥 Download Analysis Report (PDF)",
                    data=pdf_report,
                    file_name="resume_analysis_report.pdf",
                    mime="application/pdf"
                )

                # Extracted resume preview
                with st.expander("View Extracted Resume Text"):
                    st.text(resume_text)

        except Exception as error:
            st.error(f"An error occurred during analysis: {error}")
