"""Turns a profile into numbers and returns the top 3 job roles."""
import json

import numpy as np

from config import Config
from data.generate_dataset import INTERESTS, LEVELS, ROLES, SKILLS

MODEL_PATH = Config.MODEL_DIR / "role_model.keras"
ROLES_PATH = Config.MODEL_DIR / "roles.json"
_model = None


def encode(skills, interests, level):
    skills = {s.strip().lower() for s in skills}
    interests = {i.strip().lower() for i in interests}
    return np.array(
        [s in skills for s in SKILLS]
        + [i in interests for i in INTERESTS]
        + [level.strip().lower() == name for name in LEVELS],
        dtype="float32",
    )


def recommend(skills, interests, level):
    """skills and interests are comma separated strings."""
    global _model
    x = encode(skills.split(","), interests.split(","), level)
    if not x[: len(SKILLS) + len(INTERESTS)].any():
        raise ValueError("No known skill or interest found. Try: python, sql, html.")
    if not MODEL_PATH.exists():
        raise RuntimeError("Model not found. Run: python train_model.py")
    if _model is None:
        from tensorflow import keras
        _model = keras.models.load_model(MODEL_PATH)
    scores = _model.predict(x[None, :], verbose=0)[0]
    roles = json.loads(ROLES_PATH.read_text(encoding="utf-8"))
    return [
        {"role": roles[i], "score": round(float(scores[i]) * 100, 1)}
        for i in np.argsort(scores)[::-1][:3]
    ]


if __name__ == "__main__":
    for match in recommend("python, sql, flask", "web", "beginner"):
        print(f"{match['role']}: {match['score']}%")
