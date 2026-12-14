import pytest
from flask import render_template
from app import app


@pytest.fixture()
def client():
    app.config.update(TESTING=True)
    with app.test_client() as client:
        yield client


def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Your Name" in response.data
    assert b"css/style.css" in response.data
    assert b"js/main.js" in response.data


def test_portfolio_sections_present(client):
    response = client.get("/")
    assert response.status_code == 200
    html = response.data.decode("utf-8")

    for section_id in ("about", "education", "skills", "projects", "experience", "contact"):
        assert f'id="{section_id}"' in html

    assert "About Me" in html
    assert "Education" in html
    assert "Technical Skills" in html
    assert "Projects" in html
    assert "Experience &amp; Certifications" in html
    assert "Contact" in html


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
