
import unittest

from modules.resume_scorer import calculate_resume_score


class TestResumeScorer(unittest.TestCase):

    def test_full_match(self):
        """All job skills are matched."""

        matched_skills = ["python", "java", "sql"]
        job_skills = ["python", "java", "sql"]

        score = calculate_resume_score(
            matched_skills,
            job_skills
        )

        self.assertEqual(score, 100)

    def test_partial_match(self):
        """Some job skills are matched."""

        matched_skills = ["python", "java"]
        job_skills = ["python", "java", "sql", "react"]

        score = calculate_resume_score(
            matched_skills,
            job_skills
        )

        self.assertEqual(score, 50)

    def test_no_match(self):
        """No job skills are matched."""

        matched_skills = []
        job_skills = ["python", "java"]

        score = calculate_resume_score(
            matched_skills,
            job_skills
        )

        self.assertEqual(score, 0)

    def test_empty_job_skills(self):
        """Handle an empty job skills list."""

        score = calculate_resume_score([], [])

        self.assertEqual(score, 0)


if __name__ == "__main__":
    unittest.main()
