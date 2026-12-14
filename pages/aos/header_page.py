from appium.webdriver.common.appiumby import AppiumBy as By

from pages.base_page import BasePage


class HeaderPage(BasePage):
    cart_icon = (By.ID, "com.saucelabs.mydemoapp.android:id/cartRL")
    cart_icon_amount = (By.ID, "com.saucelabs.mydemoapp.android:id/cartTV")

    def click_cart_icon(self):
        self.click_element(self.cart_icon)

    def get_cart_icon_amount(self) -> int:
        if not self.is_element_visible(self.cart_icon_amount):
            return 0
        return int(self.get_text(self.cart_icon_amount))
