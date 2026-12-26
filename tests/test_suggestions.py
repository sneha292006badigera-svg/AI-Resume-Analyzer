
import unittest

from modules.suggestion_engine import generate_suggestions


class TestSuggestionEngine(unittest.TestCase):

    def test_suggestions_for_missing_skills(self):
        """Check suggestions when technical skills are missing."""

        missing_skills = ["python", "sql"]
        section_results = {
            "Education": True,
            "Skills": True,
            "Projects": False
        }

        suggestions = generate_suggestions(
            missing_skills,
            section_results
        )

        self.assertTrue(len(suggestions) > 0)

    def test_suggestions_for_missing_sections(self):
        """Check suggestions when resume sections are missing."""

        missing_skills = []
        section_results = {
            "Education": True,
            "Skills": False,
            "Projects": False
        }

        suggestions = generate_suggestions(
            missing_skills,
            section_results
        )

        self.assertTrue(len(suggestions) > 0)

    def test_no_missing_skills_or_sections(self):
        """Check suggestions when everything is present."""

        missing_skills = []
        section_results = {
            "Education": True,
            "Skills": True,
            "Projects": True
        }

        suggestions = generate_suggestions(
            missing_skills,
            section_results
        )

        self.assertIsInstance(suggestions, list)

    def test_suggestions_returned_as_list(self):
        """Check whether suggestions are returned as a list."""

        suggestions = generate_suggestions(
            ["python"],
            {"Education": True, "Skills": False}
        )

        self.assertIsInstance(suggestions, list)


if __name__ == "__main__":
    unittest.main()
