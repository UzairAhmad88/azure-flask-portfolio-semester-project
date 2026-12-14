import os
from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def home():
    """Render the personal portfolio homepage."""
    return render_template("index.html")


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
