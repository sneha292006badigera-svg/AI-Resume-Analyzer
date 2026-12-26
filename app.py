
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown(
    """
    <style>
    .main-title {
        font-size: 42px;
        font-weight: 750;
        color: #2563EB;
        margin-bottom: 5px;
    }
    .subtitle {
        font-size: 18px;
        color: #64748B;
        margin-bottom: 25px;
    }
    .hero {
        background: linear-gradient(120deg, #1E3A8A, #2563EB);
        padding: 40px;
        border-radius: 16px;
        color: white;
        margin-bottom: 30px;
    }
    .hero h2 {
        color: white;
        font-size: 30px;
    }
    .hero p {
        color: #E2E8F0;
        font-size: 17px;
    }
    .feature-card {
        background-color: var(--secondary-background-color);
        padding: 22px;
        border-radius: 12px;
        border: 1px solid rgba(128, 128, 128, 0.2);
        min-height: 175px;
    }
    .feature-card h3 {
        font-size: 19px;
        margin-bottom: 10px;
    }
    .feature-card p {
        color: var(--text-color);
        font-size: 14px;
    }
    .step-card {
        background-color: var(--secondary-background-color);
        padding: 18px;
        border-radius: 12px;
        text-align: center;
        border: 1px solid rgba(128, 128, 128, 0.2);
        min-height: 145px;
    }
    .step-number {
        font-size: 25px;
        font-weight: bold;
        color: #2563EB;
    }
    .footer {
        text-align: center;
        color: #64748B;
        padding: 20px;
        font-size: 13px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Main heading
st.markdown(
    '<div class="main-title">AI Resume Analyzer</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Analyze your resume. Identify skill gaps. Improve your career readiness.</div>',
    unsafe_allow_html=True
)

# Hero section
st.markdown(
    """
    <div class="hero">
        <h2>Build a Stronger Resume with AI-Powered Analysis</h2>
        <p>
        Compare your resume with a job description, discover matching
        and missing technical skills, identify improvement areas,
        and generate a downloadable PDF report.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

# Main navigation
st.subheader("Get Started")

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

# Features
st.header("What Can You Do With This Application?")

feature1, feature2, feature3 = st.columns(3)

with feature1:
    st.markdown(
        """<div class="feature-card">
        <h3>📄 Resume Analysis</h3>
        <p>Upload PDF or DOCX resumes and extract relevant information for analysis.</p>
        </div>""",
        unsafe_allow_html=True
    )

with feature2:
    st.markdown(
        """<div class="feature-card">
        <h3>🎯 Skill Matching</h3>
        <p>Compare resume skills with job requirements and identify matched, missing, and additional skills.</p>
        </div>""",
        unsafe_allow_html=True
    )

with feature3:
    st.markdown(
        """<div class="feature-card">
        <h3>💡 Improvement Suggestions</h3>
        <p>Receive rule-based suggestions to improve your resume based on identified skill gaps and sections.</p>
        </div>""",
        unsafe_allow_html=True
    )

feature4, feature5, feature6 = st.columns(3)

with feature4:
    st.markdown(
        """<div class="feature-card">
        <h3>📊 Analysis Dashboard</h3>
        <p>View keyword coverage, skill comparison, and resume section analysis.</p>
        </div>""",
        unsafe_allow_html=True
    )

with feature5:
    st.markdown(
        """<div class="feature-card">
        <h3>📥 PDF Reports</h3>
        <p>Generate and download detailed PDF reports containing your resume analysis results.</p>
        </div>""",
        unsafe_allow_html=True
    )

with feature6:
    st.markdown(
        """<div class="feature-card">
        <h3>🗂️ Analysis History</h3>
        <p>Store previous analyses, review results, download old reports, and manage saved records.</p>
        </div>""",
        unsafe_allow_html=True
    )

st.divider()

# Workflow
st.header("How It Works")

step1, step2, step3, step4 = st.columns(4)

with step1:
    st.markdown(
        """<div class="step-card">
        <div class="step-number">01</div>
        <h4>Upload Resume</h4>
        <p>Upload your PDF or DOCX resume.</p>
        </div>""",
        unsafe_allow_html=True
    )

with step2:
    st.markdown(
        """<div class="step-card">
        <div class="step-number">02</div>
        <h4>Enter Job Description</h4>
        <p>Paste the target job requirements.</p>
        </div>""",
        unsafe_allow_html=True
    )

with step3:
    st.markdown(
        """<div class="step-card">
        <div class="step-number">03</div>
        <h4>Analyze</h4>
        <p>Compare skills and identify gaps.</p>
        </div>""",
        unsafe_allow_html=True
    )

with step4:
    st.markdown(
        """<div class="step-card">
        <div class="step-number">04</div>
        <h4>Download Report</h4>
        <p>Get your detailed PDF report.</p>
        </div>""",
        unsafe_allow_html=True
    )

st.divider()

# Technology stack
st.header("Technology Stack")

tech1, tech2, tech3, tech4 = st.columns(4)

with tech1:
    st.info("🐍 **Python**\n\nCore programming language")

with tech2:
    st.info("🎨 **Streamlit**\n\nUser interface")

with tech3:
    st.info("🗄️ **SQLite**\n\nDatabase management")

with tech4:
    st.info("📑 **ReportLab**\n\nPDF report generation")

# Footer
st.markdown(
    """
    <div class="footer">
        AI Resume Analyzer | Built using Python and Open-Source Technologies
    </div>
    """,
    unsafe_allow_html=True
)
