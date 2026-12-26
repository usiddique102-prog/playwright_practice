class CheckoutPage:
    def __init__(self, page):
        self.page = page

    def checkout(self, first, last, pincode):
        self.page.locator(".shopping_cart_link").click()
        self.page.locator("#checkout").click()
        self.page.locator("#first-name").fill(first)
        self.page.locator("#last-name").fill(last)
        self.page.locator("#postal-code").fill(pincode)
        self.page.locator("#continue").click()
        self.page.locator("#finish").click()
