from appium.webdriver.common.appiumby import AppiumBy as By

from pages.base_page import BasePage


class ProductDetailPage(BasePage):
    list_colors = (By.ID, "com.saucelabs.mydemoapp.android:id/colorRV")
    plus_btn = (By.ID, "com.saucelabs.mydemoapp.android:id/plusIV")
    minus_btn = (By.ID, "com.saucelabs.mydemoapp.android:id/minusIV")

    add_to_cart_btn = (By.ID, "com.saucelabs.mydemoapp.android:id/cartBt")

    def is_product_detail_page(self) -> bool:
        return self.is_element_visible(self.list_colors)

    def click_plus_btn(self):
        self.click_element(self.plus_btn)

    def click_minus_btn(self):
        self.click_element(self.minus_btn)

    def increase_quantity_to(self, quantity: int):
        for _ in range(quantity - 1):
            self.click_plus_btn()

    def click_add_to_cart_btn(self):
        self.click_element(self.add_to_cart_btn)
