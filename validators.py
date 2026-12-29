"""Checks the profile form data."""
LIMITS = {"name": 60, "education": 100, "skills": 200, "interests": 200}
LEVELS = {"Beginner", "Intermediate", "Advanced"}


def validate_profile(data):
    if not isinstance(data, dict):
        raise ValueError("Send the profile as JSON.")
    profile = {}
    for field, limit in LIMITS.items():
        value = data.get(field)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Please fill in {field}.")
        if len(value.strip()) > limit:
            raise ValueError(f"{field.title()} must be {limit} characters or less.")
        profile[field] = value.strip()
    level = data.get("level")
    if not isinstance(level, str) or level not in LEVELS:
        raise ValueError("Choose a valid experience level.")
    profile["level"] = level
    return profile


def validate_steps(data):
    steps = data.get("steps") if isinstance(data, dict) else None
    if not isinstance(steps, list) or len(steps) > 100:
        raise ValueError("Send a list of up to 100 steps.")
    clean = []
    for step in steps:
        if not isinstance(step, dict):
            raise ValueError("Each step must be an object.")
        title, details, done = step.get("title"), step.get("details", ""), step.get("done")
        if not isinstance(title, str) or not 0 < len(title.strip()) <= 200:
            raise ValueError("Each step needs a title of up to 200 characters.")
        if not isinstance(details, str) or len(details) > 5000 or not isinstance(done, bool):
            raise ValueError("A step has invalid details.")
        clean.append({"title": title.strip(), "details": details, "done": done})
    return clean
