
import streamlit as st

st.title("ℹ️ About AI Resume Analyzer")

st.markdown(
    """
    Welcome to **AI Resume Analyzer**, a resume analysis application
    designed to help job seekers understand how well their resumes
    match a particular job description.

    The application identifies technical skills, highlights skill gaps,
    analyzes resume sections, and provides suggestions for improvement.
    """
)

st.divider()

# Project Overview
st.header("🎯 Project Overview")

st.write(
    """
    The main objective of this project is to simplify the process of
    comparing resumes with job descriptions.

    Users can upload their resumes, enter a job description, and receive
    a structured analysis showing matched skills, missing skills,
    additional skills, and areas that may need improvement.
    """
)

# Problem Statement
st.header("❗ Problem Statement")

st.write(
    """
    Job seekers often find it difficult to identify whether their resumes
    contain the technical skills required for a particular job.

    Manually comparing resumes with job descriptions can take time.
    This application provides a simple way to identify skill gaps and
    understand possible areas for improvement.
    """
)

st.divider()

# Key Features
st.header("✨ Key Features")

features = [
    (
        "📄 Resume Upload",
        "Upload resumes in PDF and DOCX formats."
    ),
    (
        "🎯 Skill Extraction",
        "Identify technical skills from resumes and job descriptions."
    ),
    (
        "🔍 Skill Matching",
        "Display matched, missing, and additional technical skills."
    ),
    (
        "📊 Keyword Coverage",
        "Calculate the percentage of recognized job description skills "
        "that are present in the resume."
    ),
    (
        "📝 Section Analysis",
        "Identify commonly expected resume sections and highlight missing ones."
    ),
    (
        "💡 Improvement Suggestions",
        "Generate rule-based suggestions based on identified skill gaps "
        "and missing sections."
    ),
    (
        "🗂️ Analysis History",
        "Save, view, download, and delete previous analysis records."
    ),
    (
        "📥 PDF Reports",
        "Generate downloadable reports containing analysis results."
    )
]

for feature_title, feature_description in features:
    with st.container(border=True):
        st.subheader(feature_title)
        st.write(feature_description)

st.divider()

# Technologies
st.header("🛠️ Technologies Used")

technologies = [
    ("Python", "Main programming language"),
    ("Streamlit", "Web application interface"),
    ("SQLite", "Database for storing analysis history"),
    ("PyMuPDF", "Extracting text from PDF resumes"),
    ("python-docx", "Extracting text from DOCX resumes"),
    ("ReportLab", "Generating PDF reports")
]

tech_col1, tech_col2 = st.columns(2)

for index, (technology, purpose) in enumerate(technologies):
    with (tech_col1 if index % 2 == 0 else tech_col2):
        with st.container(border=True):
            st.markdown(f"**{technology}**")
            st.caption(purpose)

st.divider()

# How analysis works
st.header("⚙️ How Does the Analysis Work?")

st.write(
    """
    1. The user uploads a PDF or DOCX resume.
    2. The application extracts readable text from the resume.
    3. The user enters a job description.
    4. The application processes the text and identifies recognized skills
       using a predefined skill dictionary.
    5. Resume skills are compared with job description skills.
    6. Keyword coverage, resume sections, and improvement suggestions
       are generated.
    7. The results are saved in the SQLite database and can be downloaded
       as a PDF report.
    """
)

st.info(
    """
    **Important:** The current application uses predefined skill matching
    and rule-based suggestions. It does not currently use a generative
    AI model or semantic language model.
    """
)

st.divider()

# Limitations
st.header("⚠️ Current Limitations")

limitations = [
    "Only PDF and DOCX resume formats are supported.",
    "Scanned PDFs without readable text are not supported because OCR "
    "is not implemented.",
    "Skill identification depends on the predefined skill dictionary.",
    "The application uses keyword matching rather than deep semantic matching.",
    "Keyword coverage is not an official ATS score and does not predict "
    "selection or interview chances.",
    "Resume section detection uses basic text-based rules."
]

for limitation in limitations:
    st.warning(limitation)

st.divider()

# Future Enhancements
st.header("🚀 Future Enhancements")

enhancements = [
    "Expand the technical skill dictionary.",
    "Introduce semantic matching for better job description comparison.",
    "Add OCR support for scanned resumes.",
    "Provide more detailed visual analytics and charts.",
    "Add job role recommendations based on resume skills.",
    "Introduce user authentication and improved data management."
]

for enhancement in enhancements:
    st.markdown(f"- {enhancement}")

st.divider()

# Footer
st.markdown(
    """
    <div style="text-align: center; padding: 20px; color: gray;">
        <h4>AI Resume Analyzer</h4>
        <p>Built using Python and Open-Source Technologies</p>
    </div>
    """,
    unsafe_allow_html=True
)
