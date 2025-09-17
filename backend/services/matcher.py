def get_career_paths(parsed_cv: dict) -> list:
    """
    Mock career path generator. In a real implementation, this would
    use an ML model (e.g., XGBoost) trained on historical data.
    """
    # Use skills from the parsed CV to give slightly different results
    if "Python" in parsed_cv.get("skills", []):
        return [
            {"path": "AI Engineer", "score": 92},
            {"path": "Data Analyst", "score": 85},
            {"path": "Backend Developer", "score": 80},
        ]
    else:
        return [
            {"path": "Software Engineer", "score": 88},
            {"path": "Web Developer", "score": 82},
            {"path": "QA Engineer", "score": 75},
        ]

def match_internships(parsed_cv: dict) -> list:
    """
    Mock internship matcher. In a real implementation, this would use
    vector embeddings (e.g., Sentence-Transformers) and a similarity search.
    """
    return [
        {
            "internship_id": 1,
            "company": "Tech Lanka Solutions",
            "title": "AI Intern",
            "score": 92,
            "explanation": "Matched due to Python + Machine Learning skills."
        },
        {
            "internship_id": 2,
            "company": "Innova Robotics",
            "title": "Robotics Engineering Intern",
            "score": 55,
            "explanation": "Low match due to missing C++ and Robotics skills."
        }
    ]
