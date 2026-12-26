
import unittest

from modules.job_matcher import match_skills


class TestJobMatcher(unittest.TestCase):

    def test_matched_skills(self):
        """Check whether common skills are identified."""

        resume_text = "python java sql"
        job_description = "python java sql react"

        result = match_skills(
            resume_text,
            job_description
        )

        self.assertIn("python", result["matched_skills"])
        self.assertIn("java", result["matched_skills"])
        self.assertIn("sql", result["matched_skills"])

    def test_missing_skills(self):
        """Check whether missing job skills are identified."""

        resume_text = "python java"
        job_description = "python java react"

        result = match_skills(
            resume_text,
            job_description
        )

        self.assertIn("react", result["missing_skills"])

    def test_additional_skills(self):
        """Check whether extra resume skills are identified."""

        resume_text = "python java html css"
        job_description = "python java"

        result = match_skills(
            resume_text,
            job_description
        )

        self.assertIn("html", result["additional_skills"])
        self.assertIn("css", result["additional_skills"])

    def test_no_common_skills(self):
        """Check when resume and job description have no common skills."""

        resume_text = "html css"
        job_description = "python java"

        result = match_skills(
            resume_text,
            job_description
        )

        self.assertEqual(result["matched_skills"], [])

    def test_result_contains_required_keys(self):
        """Check whether the result contains all required keys."""

        result = match_skills(
            "python java",
            "python sql"
        )

        self.assertIn("matched_skills", result)
        self.assertIn("missing_skills", result)
        self.assertIn("additional_skills", result)
        self.assertIn("resume_skills", result)
        self.assertIn("job_skills", result)


if __name__ == "__main__":
    unittest.main()
