
import sqlite3
import json
from pathlib import Path


# Get the project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Define database and schema paths
DATABASE_PATH = BASE_DIR / "database" / "resume_analyzer.db"
SCHEMA_PATH = BASE_DIR / "database" / "schema.sql"


# Create a database connection
def get_connection():

    connection = sqlite3.connect(DATABASE_PATH)

    return connection


# Initialize the database
def initialize_db():

    connection = get_connection()

    try:
        with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
            schema = file.read()

        connection.executescript(schema)
        connection.commit()

    finally:
        connection.close()


# Save analysis results
def save_analysis(
    resume_filename,
    job_description,
    keyword_coverage,
    matched_skills,
    missing_skills,
    additional_skills,
    section_results,
    suggestions
):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO analyses (
                resume_filename,
                job_description,
                keyword_coverage,
                matched_skills,
                missing_skills,
                additional_skills,
                section_results,
                suggestions
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                resume_filename,
                job_description,
                keyword_coverage,
                json.dumps(matched_skills),
                json.dumps(missing_skills),
                json.dumps(additional_skills),
                json.dumps(section_results),
                json.dumps(suggestions)
            )
        )

        connection.commit()

        return cursor.lastrowid

    finally:
        connection.close()


# Retrieve all saved analysis records
def get_all_analyses():

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT *
            FROM analyses
            ORDER BY created_at DESC
            """
        )

        records = cursor.fetchall()

        return records

    finally:
        connection.close()


# Delete one analysis using its ID
def delete_analysis(analysis_id):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            DELETE FROM analyses
            WHERE id = ?
            """,
            (analysis_id,)
        )

        connection.commit()

        return cursor.rowcount > 0

    finally:
        connection.close()


# Delete all analysis records
def delete_all_analyses():

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            DELETE FROM analyses
            """
        )

        connection.commit()

        return cursor.rowcount

    finally:
        connection.close()


# Run this file directly to initialize the database
if __name__ == "__main__":

    initialize_db()

    print("Database initialized successfully!")
