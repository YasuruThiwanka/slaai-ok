def parse_resume(text: str) -> dict:
    """
    Mock resume parser. In a real implementation, this would use
    spaCy, PyPDF2, or another NLP library to extract information.
    """
    print(f"Parsing resume text (first 100 chars): {text[:100]}...")
    return {
        "name": "John Doe (from CV)",
        "email": "john.doe.cv@example.com",
        "skills": ["Python", "FastAPI", "JavaScript", "SQL"]
    }
