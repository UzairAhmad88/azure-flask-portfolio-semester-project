import html as html_lib
import pytest
from flask import render_template

from app import app
from portfolio_data import PROJECTS


@pytest.fixture()
def client():
    app.config.update(TESTING=True)
    with app.test_client() as client:
        yield client


def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Uzair Ahmad" in response.data
    assert b"IMSciences" in response.data
    assert b"css/style.css" in response.data
    assert b"js/main.js" in response.data


def test_portfolio_sections_present(client):
    response = client.get("/")
    assert response.status_code == 200
    html = response.data.decode("utf-8")

    for section_id in (
        "about",
        "journey",
        "expertise",
        "projects",
        "research",
        "approach",
        "contact",
    ):
        assert f'id="{section_id}"' in html

    assert "About Me" in html
    assert "Technical Journey" in html
    assert "Technical Expertise" in html
    assert "Featured Projects" in html
    assert "Research &amp; Exploration" in html
    assert "Engineering Approach" in html
    assert "Contact" in html


@pytest.mark.parametrize("project", PROJECTS, ids=[p["slug"] for p in PROJECTS])
def test_project_case_study_pages(client, project):
    response = client.get(f"/projects/{project['slug']}")
    assert response.status_code == 200
    html = response.data.decode("utf-8")
    assert html_lib.escape(project["title"]) in html
    assert "Problem Statement" in html
    assert "Key Engineering Decisions" in html


def test_unknown_project_returns_404(client):
    response = client.get("/projects/does-not-exist")
    assert response.status_code == 404
    assert b"Page not found." in response.data


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json == {"status": "ok"}


def test_404_error_page(client):
    response = client.get("/this-page-does-not-exist")
    assert response.status_code == 404
    html = response.data.decode("utf-8")
    assert "Page not found." in html
    assert "Return to homepage" in html


def test_500_template_renders():
    with app.test_request_context("/"):
        html = render_template("500.html")
        assert "Something went wrong." in html
        assert "Return to homepage" in html
