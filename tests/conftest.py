from uuid import uuid4

import pytest
import requests


@pytest.fixture(scope="session")
def app_url():
    return "http://localhost:4173"


@pytest.fixture
def credentials():
    return {"username": f"teste-{uuid4().hex}", "password": "senha-funcional-123"}


@pytest.fixture
def http(app_url):
    with requests.Session() as session:
        def request(method, route, headers=None, **kwargs):
            return session.request(
                method, f"{app_url}{route}",
                headers={"Origin": app_url, "Accept": "text/html", **(headers or {})},
                allow_redirects=False, timeout=15, **kwargs,
            )

        yield request


@pytest.fixture
def registered(http, credentials):
    response = http("POST", "/register", data=credentials)
    assert response.status_code == 303, response.text[:300]
    assert response.headers["Location"] == "/login"
    return credentials


@pytest.fixture
def authenticated(http, registered):
    response = http("POST", "/login", data=registered)
    assert response.status_code == 302, response.text[:300]
    assert response.cookies.get("session")
    return http


@pytest.fixture
def publication():
    suffix = uuid4().hex
    return {
        "title": f"Publicacao {suffix}",
        "content": f"Conteudo funcional {suffix}",
        "tagcsv": f"tag-{suffix}",
    }


@pytest.fixture
def published(authenticated, publication):
    response = authenticated("POST", "/add", data=publication, files={"file": ("", b"")})
    assert response.status_code == 302, response.text[:300]
    return response.headers["Location"], publication
