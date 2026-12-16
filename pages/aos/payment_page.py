from appium.webdriver.common.appiumby import AppiumBy as By

from pages.base_page import BasePage


class PaymentPage(BasePage):
    input_full_name = (By.ID, "com.saucelabs.mydemoapp.android:id/nameET")
    input_card_number = (By.ID, "com.saucelabs.mydemoapp.android:id/cardNumberET")
    input_expiration_date = (By.ID, "com.saucelabs.mydemoapp.android:id/expirationDateET")
    input_security_code = (By.ID, "com.saucelabs.mydemoapp.android:id/securityCodeET")
    review_order_btn = (By.ID, "com.saucelabs.mydemoapp.android:id/paymentBtn")

    def is_payment_page(self) -> bool:
        return self.is_element_visible(self.input_card_number)

    def enter_full_name(self, full_name: str):
        self.send_keys_to_element(self.input_full_name, full_name)

    def enter_card_number(self, card_number: str):
        self.send_keys_to_element(self.input_card_number, card_number)

    def enter_expiration_date(self, expiration_date: str):
        self.send_keys_to_element(self.input_expiration_date, expiration_date)

    def enter_security_code(self, security_code: str):
        self.send_keys_to_element(self.input_security_code, security_code)

    def click_review_order_btn(self):
        self.click_element(self.review_order_btn)
