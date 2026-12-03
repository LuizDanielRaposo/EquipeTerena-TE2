import re

from playwright.sync_api import expect


def fill_credentials(page, credentials):
    page.get_by_placeholder("Username").fill(credentials["username"])
    page.get_by_placeholder("Password").fill(credentials["password"])


def sign_in(page, app_url, credentials):
    page.goto(f"{app_url}/login")
    fill_credentials(page, credentials)
    page.get_by_role("button", name="Sign In").click()
    expect(page).to_have_url(f"{app_url}/")
    expect(page.get_by_title("Sign Out")).to_be_visible()


def test_ui_01_cadastro(page, app_url, credentials):
    page.goto(f"{app_url}/login")
    page.get_by_role("link", name="Register").click()
    fill_credentials(page, credentials)
    page.get_by_role("button", name="Register").click()
    expect(page).to_have_url(f"{app_url}/login")
    sign_in(page, app_url, credentials)


def test_ui_02_login_e_logout(page, app_url, registered):
    sign_in(page, app_url, registered)
    page.get_by_title("Sign Out").click()
    expect(page.get_by_title("Sign In")).to_be_visible()
    page.goto(f"{app_url}/add")
    expect(page).to_have_url(f"{app_url}/login")


def test_ui_03_publicacao(page, app_url, registered, publication):
    sign_in(page, app_url, registered)
    page.locator('a[href="/add"]').click()
    page.get_by_placeholder("Title").fill(publication["title"])
    page.locator('textarea[name="content"]').fill(publication["content"])
    page.get_by_placeholder("Tags").fill(publication["tagcsv"])
    page.get_by_role("button", name="Save").click()
    expect(page).to_have_url(re.compile(r"/\d+/publicacao-[a-f0-9]+$"))
    expect(page).to_have_title(publication["title"])
    page.reload()
    article = page.get_by_role("article")
    expect(article.get_by_text(publication["title"], exact=True)).to_be_visible()
    expect(article.get_by_text(publication["content"], exact=True)).to_be_visible()
    expect(article.get_by_role("link", name=publication["tagcsv"])).to_be_visible()


def test_ui_04_login_invalido(page, app_url, registered):
    page.goto(f"{app_url}/login")
    fill_credentials(page, {**registered, "password": "senha-incorreta"})
    page.get_by_role("button", name="Sign In").click()
    expect(page.get_by_text("You have entered invalid credentials.")).to_be_visible()
    expect(page).to_have_url(f"{app_url}/login")
    expect(page.get_by_title("Sign Out")).to_have_count(0)
