import pytest
from playwright.sync_api import Page, expect
from login_page import LoginPage

@pytest.fixture
def login_page(page: Page):
    return LoginPage(page)

def test_login(login_page):
    login_page.login("standard_user", "secret_sauce")
    expect(login_page.page.get_by_text("Products")).to_be_visible()

def test_wrong_password(login_page):
    login_page.login("standard_user", "wrong123")
    expect(login_page.page.get_by_text("do not match")).to_be_visible()

def test_locked_user(login_page):
    login_page.login("locked_out_user", "secret_sauce")
    expect(login_page.page.get_by_text("locked out")).to_be_visible()
