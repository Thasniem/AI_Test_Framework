from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage

def test_login_success():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        login = LoginPage(page)
        login.navigate()
        login.login("student", "Password123")

        assert "Logged In Successfully" in login.get_success_message()

        browser.close()