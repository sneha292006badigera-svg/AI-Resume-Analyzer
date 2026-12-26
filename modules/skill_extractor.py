
import json
import re
from pathlib import Path


# Locate the data folder
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


# Load skills dictionary
def load_skills():
    with open(DATA_DIR / "skills.json", "r", encoding="utf-8") as file:
        return json.load(file)


# Load skill aliases
def load_aliases():
    with open(DATA_DIR / "skill_aliases.json", "r", encoding="utf-8") as file:
        return json.load(file)


# Extract skills from text
def extract_skills(text):

    skills_data = load_skills()
    aliases = load_aliases()

    # Create a list of all canonical skills
    all_skills = []

    for category_skills in skills_data.values():
        all_skills.extend(category_skills)

    found_skills = set()

    # Check canonical skill names and their aliases
    for skill in all_skills:

        skill_names = [skill]
        skill_names.extend(aliases.get(skill, []))

        for name in skill_names:

            pattern = (
                r"(?<![a-z0-9])"
                + re.escape(name.lower())
                + r"(?![a-z0-9])"
            )

            if re.search(pattern, text.lower()):
                found_skills.add(skill)

    return sorted(found_skills)

if __name__ == "__main__":

    sample_resume = """
    I have knowledge of Python, JavaScript, ML, SQL,
    React, Git and Data Structures.
    """

    skills = extract_skills(sample_resume)

    print("Extracted Skills:")

    for skill in skills:
        print("-", skill)
