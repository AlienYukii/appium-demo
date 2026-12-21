from appium.webdriver.common.appiumby import AppiumBy as By

from pages.base_page import BasePage


class CartPage(BasePage):
    no_cart_item = (By.ID, "com.saucelabs.mydemoapp.android:id/noItemTitleTV")
    cart_item_name = (By.ID, "com.saucelabs.mydemoapp.android:id/titleTV")
    cart_item_price = (By.ID, "com.saucelabs.mydemoapp.android:id/priceTV")
    cart_item_quantity = (By.ID, "com.saucelabs.mydemoapp.android:id/noTV")
    total_price = (By.ID, "com.saucelabs.mydemoapp.android:id/totalPriceTV")
    checkout_btn = (By.ID, "com.saucelabs.mydemoapp.android:id/cartBt")
    remove_btn = (By.ID, "com.saucelabs.mydemoapp.android:id/removeBt")

    def is_cart_page(self) -> bool:
        return self.is_element_visible(self.total_price) or self.is_element_visible(self.no_cart_item)

    def is_cart_empty(self) -> bool:
        return self.is_element_visible(self.no_cart_item)

    def get_cart_item_name(self) -> str:
        return self.get_text(self.cart_item_name)

    def get_cart_item_price(self) -> str:
        return self.get_text(self.cart_item_price)

    def get_cart_item_quantity(self) -> int:
        return int(self.get_text(self.cart_item_quantity))

    def click_checkout_btn(self):
        self.click_element(self.checkout_btn)

    def click_remove_btn(self):
        self.click_element(self.remove_btn)
