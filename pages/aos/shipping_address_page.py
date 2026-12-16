from appium.webdriver.common.appiumby import AppiumBy as By

from pages.base_page import BasePage


class ShippingAddressPage(BasePage):
    input_full_name = (By.ID, "com.saucelabs.mydemoapp.android:id/fullNameET")
    input_address = (By.ID, "com.saucelabs.mydemoapp.android:id/address1ET")
    input_city = (By.ID, "com.saucelabs.mydemoapp.android:id/cityET")
    input_zip_code = (By.ID, "com.saucelabs.mydemoapp.android:id/zipET")
    input_country = (By.ID, "com.saucelabs.mydemoapp.android:id/countryET")
    to_payment_btn = (By.ID, "com.saucelabs.mydemoapp.android:id/paymentBtn")

    def is_shipping_address_page(self) -> bool:
        return self.is_element_visible(self.input_address)

    def enter_full_name(self, full_name: str):
        self.send_keys_to_element(self.input_full_name, full_name)

    def enter_address(self, address: str):
        self.send_keys_to_element(self.input_address, address)

    def enter_city(self, city: str):
        self.send_keys_to_element(self.input_city, city)

    def enter_zip_code(self, zip_code: str):
        self.send_keys_to_element(self.input_zip_code, zip_code)

    def enter_country(self, country: str):
        self.send_keys_to_element(self.input_country, country)

    def click_to_payment_btn(self):
        self.click_element(self.to_payment_btn)
