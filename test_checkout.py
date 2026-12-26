from playwright.sync_api import Page, expect
from login_page import LoginPage
from inventory_page import InventoryPage
from checkout_page import CheckoutPage

def test_checkout(page: Page):
    LoginPage(page).login("standard_user", "secret_sauce")
    InventoryPage(page).add_backpack_to_cart()
    CheckoutPage(page).checkout("Test", "User", "600001")
    expect(page.get_by_text("Thank you for your order")).to_be_visible()
