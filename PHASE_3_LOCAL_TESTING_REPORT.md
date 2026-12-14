# Phase 3 — Local Environment Setup, Testing, and Verification Report

## A. Phase Summary

- **Phase Name:** Phase 3 — Local Environment Setup, Testing, and Verification
- **Completion Status:** Completed
- **Date and Time:** 2026-12-14 12:50 (UTC+05:00)
- **Project Directory:** `D:\web\New folder\azure-flask-portfolio-semester-project`

---

## B. Environment Verification

- **Operating System:** Windows (`win32`)
- **uv Version:** `uv 0.12.7 (61291a8ca 2026-08-27 x86_64-pc-windows-msvc)`
- **Python Version:** `Python 3.11.16` (`cpython-3.11.16-windows-x86_64-none`)
- **Virtual Environment Location:** `D:\web\New folder\azure-flask-portfolio-semester-project\.venv`
- **Python Executable Path (inside `.venv`):** `D:\web\New folder\azure-flask-portfolio-semester-project\.venv\Scripts\python.exe`
- **pip Version:** `pip 26.3.1`

---

## C. Dependencies

- **Installation Commands:**
  1. `uv venv --python 3.11 --seed .venv`
  2. `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`
  3. `.\.venv\Scripts\Activate.ps1`
  4. `python -m pip install --upgrade pip`
  5. `pip install -r requirements.txt`
  6. `pip install pytest`
- **Installation Status:** All dependencies installed cleanly inside `.venv` (no global packages installed).
- **Installed Packages (`pip list`):**
  - `Flask` (`3.1.3`)
  - `gunicorn` (`23.0.0`) — included for Azure Linux hosting; not executed on Windows
  - `pytest` (`9.2.0`)
  - Supporting dependencies: `blinker` (`1.9.0`), `click` (`8.5.1`), `colorama` (`0.4.6`), `iniconfig` (`2.3.1`), `itsdangerous` (`2.2.0`), `Jinja2` (`3.1.6`), `MarkupSafe` (`3.0.4`), `packaging` (`26.4`), `pip` (`26.3.1`), `pluggy` (`1.7.0`), `Pygments` (`2.21.0`), `setuptools` (`84.2.1`), `Werkzeug` (`3.1.9`), `wheel` (`0.48.0`)

---

## D. Automated Testing

Command executed: `pytest -v` (after resolving `pytest.ini` import path; see Section H).

| Test | Expected Result | Actual Result | Status |
|------|-----------------|---------------|--------|
| `tests/test_app.py::test_home_page_loads` | `/` returns HTTP 200 and includes `"Your Name"`, `css/style.css`, and `js/main.js` | HTTP 200 with expected content and asset references | PASSED |
| `tests/test_app.py::test_portfolio_sections_present` | `/` renders `#about`, `#education`, `#skills`, `#projects`, `#experience`, `#contact` and their headings | All 6 section IDs and headings verified in HTML | PASSED |
| `tests/test_app.py::test_health_endpoint` | `/health` returns HTTP 200 and `{"status": "ok"}` | HTTP 200 with JSON `{"status": "ok"}` | PASSED |
| `tests/test_app.py::test_404_error_page` | Unknown route returns HTTP 404 with custom error message and home link | HTTP 404 rendering `"Page not found."` and `"Return to homepage"` | PASSED |
| `tests/test_app.py::test_500_template_renders` | `500.html` renders user-friendly message and home link | Rendered `"Something went wrong."` and `"Return to homepage"` | PASSED |

**Exact pytest summary:** `5 passed in 0.65s` (5 passed, 0 failed, 0 skipped, 0 errors).

---

## E. Local Application Verification

- **Server Startup Result:** `python app.py` started cleanly on `http://127.0.0.1:5000` (`Serving Flask app 'app'`, `Debug mode: off`). Stopped cleanly after verification.
- **Browser Verification Method:** Automated headless browser verification against `http://127.0.0.1:5000` at desktop (`1280x800`) and mobile (`375x812`) viewports.
- **Homepage Verification:** `http://127.0.0.1:5000/` returned HTTP 200 OK with zero console errors; all 9 portfolio sections (Navigation, Hero, About Me, Education, Technical Skills, Projects, Experience & Certifications, Contact, Footer) rendered visibly.
- **Health Endpoint Verification:** `http://127.0.0.1:5000/health` returned HTTP 200 OK with body `{"status":"ok"}`.
- **Static CSS Verification:** `/static/css/style.css` and Google Fonts (`DM Sans` / `Manrope`) returned HTTP 200 OK; forest green (`#236b50`) and off-white (`#f7f8f4`) styling and card/grid layouts were applied.
- **JavaScript Verification:** `/static/js/main.js` returned HTTP 200 OK; footer `#year` populated with `2026`, and clicking the `Projects` navigation link scrolled to `#projects`.
- **Responsive Layout Verification:** At `375x812` mobile viewport, layout adapted cleanly with no horizontal overflow; clicking `.nav-toggle` toggled `aria-expanded` between `"false"` and `"true"` and opened/closed the vertical mobile menu.

---

## F. Deployment Compatibility

- **`Procfile` Inspection:** `web: gunicorn --bind=0.0.0.0 --timeout 600 app:app` — valid Linux App Service startup command.
- **Gunicorn Configuration:** `gunicorn>=22.0,<24.0` is listed in `requirements.txt` and installed as `23.0.0`.
- **Flask Entry Point:** `app.py` exposes `app = Flask(__name__)`, matching `app:app` in `Procfile`.
- **`requirements.txt` Inspection:** Contains `Flask>=3.0,<4.0` and `gunicorn>=22.0,<24.0` (no unnecessary dependencies).
- **GitHub Actions Workflow Inspection (`.github/workflows/azure-deploy.yml`):**
  - `test` job runs on `ubuntu-latest` with Python `3.12`, installs `requirements.txt` + `pytest`, and runs `pytest`.
  - `deploy` job depends on `test` (`needs: test`), runs on `main`, and references `${{ secrets.AZURE_CREDENTIALS }}` and `${{ secrets.AZURE_WEBAPP_NAME }}`.
  - **Note:** Local verification used Python `3.11.16` while the workflow specifies Python `3.12`; both are compatible with Flask `3.x` and Gunicorn `23.0.0`, and `pytest.ini` now includes `pythonpath = .` so `pytest` in GitHub Actions will also resolve `from app import app` cleanly.

---

## G. Files Created or Modified

- **Created (Environment / Artifacts):**
  - `.venv/` — Local Python 3.11.16 virtual environment (excluded from Git via `.gitignore`).
  - `PHASE_3_LOCAL_TESTING_REPORT.md` — This Phase 3 verification report.
- **Modified:**
  - `pytest.ini` — Added `pythonpath = .` so `pytest` resolves the project root module `app` when invoked directly.

---

## H. Errors and Resolutions

1. **Error Encountered:** Initial `pytest -v` run failed during collection with:
   `ModuleNotFoundError: No module named 'app'` in `tests/test_app.py:3`.
2. **Root Cause:** Running `pytest` directly (as configured in both local testing and `.github/workflows/azure-deploy.yml`) does not automatically add the project root directory to `sys.path` unless `pythonpath = .` is set in `pytest.ini` or `tests/__init__.py` exists.
3. **Fix Applied:** Added `pythonpath = .` to `pytest.ini`.
4. **Retest Result:** Re-ran `pytest -v`; all 5 tests collected and passed (`5 passed in 0.65s`).

---

## I. Remaining Issues

- **Personalization:** `templates/index.html` still contains structured placeholder text (`Your Name`, `Your University Name`, `your.email@example.com`) ready to be personalized before or after GitHub setup.
- **Git / GitHub:** Git repository has not been initialized yet (`.git` does not exist); `.gitignore` already excludes `.venv/`, `.env`, `.pytest_cache/`, and `__pycache__/`.
- **Azure:** No Azure resources or GitHub Actions secrets are configured yet (planned for a later phase).

---

## J. Next Phase

**Recommended Next Step:** Proceed to **Phase 4 — Git and GitHub Repository Setup** (verify Git user configuration, initialize the repository, verify `.gitignore` excludes `.venv/` and `.env`, create the initial commit, and push to GitHub).
