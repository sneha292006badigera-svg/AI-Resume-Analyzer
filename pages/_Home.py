
import streamlit as st

st.title("📄 AI Resume Analyzer")

st.markdown(
    "### Analyze your resume. Identify skill gaps. Improve your career readiness."
)

st.markdown(
    """
    <div style="
        background: linear-gradient(120deg, #1E3A8A, #2563EB);
        padding: 35px;
        border-radius: 15px;
        color: white;
    ">
        <h2>Build a Stronger Resume</h2>
        <p>
        Compare your resume with a job description, discover matching
        and missing technical skills, identify improvement areas,
        and generate a downloadable PDF report.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()

st.header("Get Started")

col1, col2 = st.columns(2)

with col1:
    st.page_link(
        "pages/_Analyze_Resume.py",
        label="🔍 Analyze Your Resume",
        use_container_width=True
    )

with col2:
    st.page_link(
        "pages/_Analysis_History.py",
        label="📊 View Analysis History",
        use_container_width=True
    )

st.divider()

st.header("What Can You Do With This Application?")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("📄 Resume Analysis")
    st.write("Upload PDF or DOCX resumes and extract relevant information.")

with col2:
    st.subheader("🎯 Skill Matching")
    st.write("Identify matched, missing, and additional technical skills.")

with col3:
    st.subheader("💡 Improvement Suggestions")
    st.write("Receive suggestions based on your resume analysis.")

col4, col5, col6 = st.columns(3)

with col4:
    st.subheader("📊 Analysis Dashboard")
    st.write("View keyword coverage and resume section analysis.")

with col5:
    st.subheader("📥 PDF Reports")
    st.write("Generate and download detailed PDF reports.")

with col6:
    st.subheader("🗂️ Analysis History")
    st.write("Review previous analyses and manage saved records.")

st.divider()

st.header("How It Works")

step1, step2, step3, step4 = st.columns(4)

with step1:
    st.subheader("01")
    st.write("Upload Resume")

with step2:
    st.subheader("02")
    st.write("Enter Job Description")

with step3:
    st.subheader("03")
    st.write("Analyze Skills")

with step4:
    st.subheader("04")
    st.write("Download Report")

st.divider()

st.header("Technology Stack")

tech1, tech2, tech3, tech4 = st.columns(4)

with tech1:
    st.info("🐍 Python")

with tech2:
    st.info("🎨 Streamlit")

with tech3:
    st.info("🗄️ SQLite")

with tech4:
    st.info("📑 ReportLab")

st.caption(
    "AI Resume Analyzer | Built using Python and Open-Source Technologies"
)
