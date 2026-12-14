from appium.webdriver.common.appiumby import AppiumBy as By

from pages.base_page import BasePage

class Header_page(BasePage):
    cart_icon = (By.ID, "com.saucelabs.mydemoapp.android:id/cartRL")
    sort_icon = (By.ID, "com.saucelabs.mydemoapp.android:id/sortIV")

    def click_cart_icon(self):
        self.click_element(self.cart_icon)

    def click_sort_icon(self):
        self.click_element(self.sort_icon)