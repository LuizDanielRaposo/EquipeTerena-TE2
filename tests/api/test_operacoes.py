import re

import requests


def assert_redirect(response, status, location):
    assert response.status_code == status
    assert response.headers["Location"] == location
    assert response.content == b""


def assert_html(response, status, *expected):
    assert response.status_code == status
    assert "text/html" in response.headers["Content-Type"]
    for fragment in expected:
        assert fragment in response.text


def test_api_01_cadastro(http, credentials):
    assert_redirect(http("POST", "/register", data=credentials), 303, "/login")
    assert_html(http("GET", "/login"), 200, "<title>Login</title>")


def test_api_02_login(http, registered):
    response = http("POST", "/login", data=registered)
    assert_redirect(response, 302, "/")
    assert response.cookies.get("session")
    assert_html(http("GET", "/add"), 200, "<title>Add New Post</title>")


def test_api_03_criacao(authenticated, publication):
    response = authenticated("POST", "/add", data=publication, files={"file": ("", b"")})
    assert response.status_code == 302
    location = response.headers["Location"]
    assert re.fullmatch(r"/\d+/publicacao-[a-f0-9]+", location)
    assert_redirect(response, 302, location)
    assert_html(authenticated("GET", location), 200, publication["title"], publication["content"])


def test_api_04_consulta_publica(app_url, published):
    location, publication = published
    response = requests.get(f"{app_url}{location}", allow_redirects=False, timeout=15)
    assert_html(
        response, 200, f"<title>{publication['title']}</title>",
        f"<p>{publication['content']}</p>", f'/tag/{publication["tagcsv"]}',
    )


def test_api_05_busca(http, published):
    location, publication = published
    match = http("GET", "/search", params={"q": publication["title"]})
    assert_html(match, 200, f'href="{location}"', publication["title"])
    no_match = http("GET", "/search", params={"q": f"{publication['title']}-ausente"})
    assert_html(no_match, 200, "Empty.")
    assert f'href="{location}"' not in no_match.text


def test_api_06_logout(authenticated):
    response = authenticated(
        "POST", "/logout", headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    assert_redirect(response, 302, "/")
    assert_redirect(authenticated("GET", "/add"), 303, "/login")


def test_api_07_login_invalido(http, registered):
    response = http("POST", "/login", data={**registered, "password": "senha-incorreta"})
    assert_html(response, 400, "You have entered invalid credentials.")
    assert "session" not in response.cookies


def test_api_08_cadastro_duplicado(http, registered):
    response = http("POST", "/register", data=registered)
    assert_html(response, 400, "<strong>Username</strong> already exists.")
