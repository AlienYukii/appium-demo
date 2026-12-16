from appium.webdriver.common.appiumby import AppiumBy as By

from pages.base_page import BasePage


class CheckoutCompletePage(BasePage):
    complete_title = (By.ID, "com.saucelabs.mydemoapp.android:id/completeTV")
    continue_shopping_btn = (By.ID, "com.saucelabs.mydemoapp.android:id/shoopingBt")

    def is_checkout_complete_page(self) -> bool:
        return self.is_element_visible(self.complete_title)

    def get_complete_title(self) -> str:
        return self.get_text(self.complete_title)

    def click_continue_shopping_btn(self):
        self.click_element(self.continue_shopping_btn)
