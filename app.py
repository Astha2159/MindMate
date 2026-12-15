"""
app.py — MindMate Flask application entrypoint.

Page routes render standalone HTML files from templates/ (each file is a
complete document — no {% extends %} / {% block %} template inheritance is
used anywhere, per the project spec). API routes are grouped into
blueprints under routes/.
"""
import os
from functools import wraps
from flask import Flask, render_template, session, redirect, url_for, request

from config import Config
from database.db import init_db_if_needed

from routes.auth_routes import auth_bp
from routes.assessment_routes import assessment_bp
from routes.mood_routes import mood_bp
from routes.journal_routes import journal_bp
from routes.chatbot_routes import chatbot_bp
from routes.wellness_routes import wellness_bp
from routes.game_routes import game_bp
from routes.recommendation_routes import recommendation_bp
from routes.admin_routes import admin_bp

app = Flask(__name__)
app.config.from_object(Config)

init_db_if_needed()

app.register_blueprint(auth_bp, url_prefix="/api")
app.register_blueprint(assessment_bp, url_prefix="/api")
app.register_blueprint(mood_bp, url_prefix="/api")
app.register_blueprint(journal_bp, url_prefix="/api")
app.register_blueprint(chatbot_bp, url_prefix="/api")
app.register_blueprint(wellness_bp, url_prefix="/api")
app.register_blueprint(game_bp, url_prefix="/api")
app.register_blueprint(recommendation_bp, url_prefix="/api")
app.register_blueprint(admin_bp, url_prefix="/api/admin")


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("user_id"):
            return redirect(url_for("login_page"))
        return view(*args, **kwargs)
    return wrapped


# ---------------- Public pages ----------------
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/login")
def login_page():
    return render_template("login.html")


@app.route("/register")
def register_page():
    return render_template("register.html")


@app.route("/about")
def about_page():
    return render_template("about.html")


@app.route("/contact")
def contact_page():
    return render_template("contact.html")


@app.route("/crisis-support")
def crisis_support_page():
    return render_template("crisis-support.html")


# ---------------- Authenticated pages ----------------
@app.route("/dashboard")
@login_required
def dashboard_page():
    return render_template("dashboard.html", full_name=session.get("full_name", "there"))


@app.route("/assessment")
@login_required
def assessment_page():
    return render_template("assessment.html")


@app.route("/assessment-result")
@login_required
def assessment_result_page():
    return render_template("assessment-result.html")


@app.route("/mood")
@login_required
def mood_page():
    return render_template("mood.html")


@app.route("/journal")
@login_required
def journal_page():
    return render_template("journal.html")


@app.route("/chatbot")
@login_required
def chatbot_page():
    return render_template("chatbot.html")


@app.route("/wellness")
@login_required
def wellness_page():
    return render_template("wellness.html")


@app.route("/games")
@login_required
def games_page():
    return render_template("games.html")


@app.route("/game-bubble")
@login_required
def game_bubble_page():
    return render_template("game-bubble.html")


@app.route("/game-ripple")
@login_required
def game_ripple_page():
    return render_template("game-ripple.html")


@app.route("/game-maze")
@login_required
def game_maze_page():
    return render_template("game-maze.html")


@app.route("/game-coloring")
@login_required
def game_coloring_page():
    return render_template("game-coloring.html")


@app.route("/game-garden")
@login_required
def game_garden_page():
    return render_template("game-garden.html")


@app.route("/recommendations")
@login_required
def recommendations_page():
    return render_template("recommendations.html")


@app.route("/progress")
@login_required
def progress_page():
    return render_template("progress.html")


@app.route("/profile")
@login_required
def profile_page():
    return render_template("profile.html")


@app.route("/settings")
@login_required
def settings_page():
    return render_template("settings.html")


# ---------------- Admin pages ----------------
@app.route("/admin-login")
def admin_login_page():
    return render_template("admin-login.html")


@app.route("/admin-dashboard")
def admin_dashboard_page():
    if not session.get("admin_id"):
        return redirect(url_for("admin_login_page"))
    return render_template("admin-dashboard.html")


if __name__ == "__main__":
    app.run(debug=True, port=5000)
