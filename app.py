import os
from flask import Flask, abort, render_template

from portfolio_data import (
    ENGINEERING_PRINCIPLES,
    EXPERTISE_CATEGORIES,
    JOURNEY_STAGES,
    PROFILE,
    PROJECTS,
    RESEARCH_INTERESTS,
    get_project_by_slug,
)

app = Flask(__name__)


@app.context_processor
def inject_profile():
    """Make profile metadata available across all templates (including error pages)."""
    return {"profile": PROFILE}


@app.route("/")
def home():
    """Render the personal portfolio homepage."""
    featured_projects = [p for p in PROJECTS if p["tier"] == "featured"]
    supporting_projects = [p for p in PROJECTS if p["tier"] == "supporting"]
    return render_template(
        "index.html",
        journey=JOURNEY_STAGES,
        expertise=EXPERTISE_CATEGORIES,
        featured_projects=featured_projects,
        supporting_projects=supporting_projects,
        research=RESEARCH_INTERESTS,
        principles=ENGINEERING_PRINCIPLES,
    )


@app.route("/projects/<slug>")
def project_detail(slug):
    """Render an individual project case-study page."""
    project = get_project_by_slug(slug)
    if project is None:
        abort(404)

    current_index = PROJECTS.index(project)
    prev_project = PROJECTS[current_index - 1] if current_index > 0 else None
    next_project = PROJECTS[current_index + 1] if current_index < len(PROJECTS) - 1 else None

    return render_template(
        "project_detail.html",
        project=project,
        prev_project=prev_project,
        next_project=next_project,
    )


@app.route("/health")
def health():
    """Health-check endpoint for Azure App Service and monitoring."""
    return {"status": "ok"}, 200


@app.errorhandler(404)
def page_not_found(_error):
    """Render a user-friendly 404 page without exposing internal details."""
    return render_template("404.html"), 404


@app.errorhandler(500)
def internal_server_error(_error):
    """Render a user-friendly 500 page without exposing internal exceptions."""
    return render_template("500.html"), 500


if __name__ == "__main__":
    debug_mode = os.environ.get("FLASK_DEBUG", "false").lower() in ("1", "true", "yes")
    port = int(os.environ.get("PORT", 5000))
    app.run(host="127.0.0.1", port=port, debug=debug_mode)
