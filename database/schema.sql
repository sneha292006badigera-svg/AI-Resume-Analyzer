
CREATE TABLE IF NOT EXISTS analyses (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    resume_filename TEXT NOT NULL,

    job_description TEXT NOT NULL,

    keyword_coverage REAL,

    matched_skills TEXT,

    missing_skills TEXT,

    additional_skills TEXT,

    section_results TEXT,

    suggestions TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);
