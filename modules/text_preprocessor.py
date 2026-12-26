
import re


def clean_text(text):
    """
    Clean extracted resume text.
    """

    # Convert text to lowercase
    text = text.lower()

    # Remove extra spaces and newline characters
    text = re.sub(r"\s+", " ", text)

    # Preserve useful characters in technical skills
    text = re.sub(r"[^a-z0-9+#.\-\s]", "", text)

    # Remove extra spaces
    text = text.strip()

    return text


if __name__ == "__main__":

    sample_text = """
    PYTHON DEVELOPER

    Skills: Python, Java & HTML!!!
    Machine-Learning and Node.js
    """

    cleaned_text = clean_text(sample_text)

    print("Original Text:")
    print(sample_text)

    print("\nCleaned Text:")
    print(cleaned_text)
