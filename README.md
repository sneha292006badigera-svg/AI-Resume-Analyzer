# AI Resume Analyzer

## Project Overview

AI Resume Analyzer is a web-based application developed using Python and Streamlit. It helps job seekers evaluate how well their resumes match a given job description.

The application extracts information from uploaded resumes, identifies relevant technical skills, highlights missing skills, analyzes important resume sections, and provides rule-based improvement suggestions.

## Features

- **Resume Upload:** Upload resumes in PDF and DOCX formats.
- **Text Extraction:** Extract text from uploaded resumes.
- **Job Description Analysis:** Analyze job descriptions to identify required technical skills.
- **Skill Matching:** Identify matched, missing, and additional skills.
- **Keyword Coverage:** Calculate the percentage of recognized job-description skills found in the resume.
- **Section Analysis:** Check for important resume sections.
- **Improvement Suggestions:** Generate suggestions based on missing skills and sections.
- **Analysis Dashboard:** Display results in an organized dashboard.
- **Analysis History:** Save and review previous analyses.
- **PDF Reports:** Generate downloadable PDF reports.
- **History Management:** Delete individual analysis records or clear all records.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | Web application interface |
| PyMuPDF | PDF text extraction |
| python-docx | DOCX text extraction |
| scikit-learn | Supporting machine-learning library |
| SQLite | Database management |
| ReportLab | PDF report generation |

## Project Structure

```text
AI Resume Analyzer/
│
├── app.py
├── pages/
├── modules/
├── database/
├── utils/
├── data/
├── tests/
├── assets/
├── reports/
├── config/
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
```

### 2. Navigate to the project folder

```bash
cd "AI Resume Analyzer"
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

For Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## Run the Application

Start the application using:

```bash
streamlit run app.py
```

The application will open in your default web browser.

## Running Automated Tests

Run all project tests using:

```bash
python -m unittest discover -s tests -v
```

## How to Use

1. Open the application.
2. Navigate to the Resume Analysis page.
3. Upload a resume in PDF or DOCX format.
4. Enter the target job description.
5. Start the analysis.
6. Review matched, missing, and additional skills.
7. Check resume section analysis and improvement suggestions.
8. Download the PDF report.
9. Visit Analysis History to review previous analyses.

## Current Limitations

- Skill identification depends on a predefined skill dictionary.
- Keyword coverage is not an official ATS score or a prediction of job selection.
- Suggestions are generated using predefined rules, not a generative AI model.
- Scanned PDFs without extractable text are not currently supported.
- Resume section detection uses basic text-based checks.

## Future Enhancements

- Integrate semantic skill matching.
- Support additional resume formats.
- Improve resume section detection.
- Add advanced job-role recommendations.
- Introduce more comprehensive resume evaluation techniques.

## Project Status

## Project Team

This project was collaboratively developed by:

| Name | GitHub Profile |
|---|---|
| Sneha Basavaraja Badigera | [GitHub](https://github.com/sneha292006badigera-svg) |
| Akshaya CH | [GitHub](https://github.com/akshayach857-hub) |
| Saniya Mithaigar | [GitHub](https://github.com/Saniya06M) |

## Project Status

Core application features and automated tests have been implemented. Further improvements are planned.

---

**Developed collaboratively as a student project.**

---

**Developed as a student project.**