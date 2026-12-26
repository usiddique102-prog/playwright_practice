class InventoryPage:
    def __init__(self, page):
        self.page = page
        self.add_backpack = page.locator("#add-to-cart-sauce-labs-backpack")
        self.cart_count = page.locator(".shopping_cart_badge")

    def add_backpack_to_cart(self):
        self.add_backpack.click()

    def remove_backpack(self):
        self.page.locator("#remove-sauce-labs-backpack").click()
