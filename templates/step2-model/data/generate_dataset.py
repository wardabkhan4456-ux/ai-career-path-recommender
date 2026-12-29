"""Synthetic training data: each role has typical skills and interests."""
import csv
import random
from pathlib import Path

# role: (skills, interests)
ROLES = {
    "Frontend Developer": ("html,css,javascript,react,typescript,git", "web,design"),
    "Backend Developer": ("python,flask,django,sql,api,git", "web,backend"),
    "Data Analyst": ("sql,excel,python,statistics,power bi,tableau", "data,business"),
    "Data Scientist": ("python,statistics,pandas,machine learning,sql,numpy", "data,ai,research"),
    "ML Engineer": ("python,tensorflow,pytorch,machine learning,docker,numpy", "ai,research"),
    "DevOps Engineer": ("linux,docker,kubernetes,ci/cd,aws,git", "automation,cloud"),
    "Cloud Engineer": ("aws,azure,linux,networking,terraform,docker", "cloud,infrastructure"),
    "Cybersecurity Analyst": ("networking,linux,security,firewalls,python,cryptography", "security,research"),
    "Mobile App Developer": ("java,kotlin,flutter,dart,swift,api", "mobile,design"),
    "UI/UX Designer": ("figma,wireframing,prototyping,user research,css,html", "design,mobile"),
    "QA Engineer": ("testing,selenium,javascript,python,api,sql", "quality,automation"),
    "Database Administrator": ("sql,mysql,postgresql,backup,linux,mongodb", "data,infrastructure"),
}
LEVELS = ["beginner", "intermediate", "advanced"]
SKILLS = sorted({s for skills, _ in ROLES.values() for s in skills.split(",")})
INTERESTS = sorted({i for _, items in ROLES.values() for i in items.split(",")})


def generate(samples_per_role=500, seed=42):
    rng = random.Random(seed)
    rows = []
    for role, (skills, interests) in ROLES.items():
        skills, interests = skills.split(","), interests.split(",")
        for _ in range(samples_per_role):
            level = rng.randrange(3)
            count = rng.randint(1 + level, 3 + level)
            picked = rng.sample(skills, count)
            if rng.random() < 0.3:  # unrelated skill, like real profiles
                picked.append(rng.choice(SKILLS))
            liked = rng.sample(interests, rng.randint(1, len(interests)))
            rows.append((sorted(set(picked)), liked, LEVELS[level], role))
    rng.shuffle(rows)
    return rows


if __name__ == "__main__":
    path = Path(__file__).with_name("dataset.csv")
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["skills", "interests", "level", "role"])
        for skills, interests, level, role in generate():
            writer.writerow([";".join(skills), ";".join(interests), level, role])
    print(f"Saved {path}")
