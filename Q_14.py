
def practical_14():
    """Recommend electives based on student interests and skills."""
    courses = {
        "Artificial Intelligence": {"python", "mathematics", "logic"},
        "Machine Learning": {"python", "mathematics", "statistics"},
        "Web Development": {"html", "css", "javascript"},
        "Data Science": {"python", "statistics", "sql"},
        "Cyber Security": {"networking", "linux", "programming"},
        "Cloud Computing": {"networking", "linux", "programming"}
    }
    interests = {
        item.strip().lower()
        for item in input("Enter interests/skills separated by commas: ").split(",")
        if item.strip()
    }

    ranked = []
    for course, skills in courses.items():
        matched = interests & skills
        if matched:
            ranked.append((len(matched), course, sorted(matched)))

    ranked.sort(reverse=True)
    if not ranked:
        print("No matching elective found. Try: python, statistics, web, networking, SQL.")
    else:
        print("\nRecommended electives:")
        for score, course, matched in ranked:
            print(f"{course}: {score} match(es) - {', '.join(matched)}")
practical_14()