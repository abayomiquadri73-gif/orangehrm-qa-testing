from playwright.sync_api import Page, expect

BASE_URL = "https://opensource-demo.orangehrmlive.com"

def test_login_page_loads(page: Page):
    page.goto(f"{BASE_URL}/web/index.php/auth/login")
    expect(page.get_by_placeholder("Username")).to_be_visible()
    expect(page.get_by_placeholder("Password")).to_be_visible()
