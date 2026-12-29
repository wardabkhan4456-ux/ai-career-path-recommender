from flask import Flask, jsonify, render_template, request

from config import Config
from database import get_progress, init_db, latest_profile, save_profile, save_steps
from gemini_service import create_path
from recommender import recommend
from validators import validate_profile, validate_steps


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    init_db()

    @app.get("/")
    def home():
        return render_template("index.html")

    @app.get("/api/health")
    def health():
        return jsonify(
            status="ok",
            gemini_configured=bool(
                app.config["GEMINI_API_KEY"] and app.config["GEMINI_MODEL"]
            ),
        )

    @app.get("/api/profile")
    def get_profile():
        return jsonify(profile=latest_profile())

    @app.post("/api/profile")
    def post_profile():
        try:
            profile = validate_profile(request.get_json(silent=True))
            matches = recommend(profile["skills"], profile["interests"], profile["level"])
            save_profile(profile, matches)
        except ValueError as error:
            return jsonify(error=str(error)), 400
        except RuntimeError as error:
            return jsonify(error=str(error)), 503
        except Exception:
            app.logger.exception("Could not save profile")
            return jsonify(error="Something went wrong. Check the terminal."), 500
        return jsonify(profile={**profile, "matches": matches})

    @app.post("/api/learning-path")
    def learning_path():
        data = request.get_json(silent=True)
        role = data.get("role") if isinstance(data, dict) else None
        profile = latest_profile()
        if not profile or role not in [m["role"] for m in profile["matches"]]:
            return jsonify(error="Save your profile, then choose one of your matches."), 400
        try:
            return jsonify(path=create_path(profile, role))
        except RuntimeError as error:
            return jsonify(error=str(error)), 503

    @app.get("/api/progress")
    def read_progress():
        return jsonify(get_progress())

    @app.put("/api/progress")
    def write_progress():
        try:
            save_steps(validate_steps(request.get_json(silent=True)))
        except ValueError as error:
            return jsonify(error=str(error)), 400
        return jsonify(get_progress())

    return app


if __name__ == "__main__":
    create_app().run(debug=True)
