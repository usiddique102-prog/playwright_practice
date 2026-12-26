from playwright.sync_api import Page, expect
from login_page import LoginPage
from inventory_page import InventoryPage

def test_add_to_cart(page: Page):
    LoginPage(page).login("standard_user", "secret_sauce")
    inventory = InventoryPage(page)
    inventory.add_backpack_to_cart()
    expect(inventory.cart_count).to_have_text("1")

def test_remove_from_cart(page: Page):
    LoginPage(page).login("standard_user", "secret_sauce")
    inventory = InventoryPage(page)
    inventory.add_backpack_to_cart()
    inventory.remove_backpack()
    expect(inventory.cart_count).to_be_hidden()
