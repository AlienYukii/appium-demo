from appium.webdriver.common.appiumby import AppiumBy as By

from pages.base_page import BasePage


class LoginPage(BasePage):
    input_username = (By.ID, "com.saucelabs.mydemoapp.android:id/nameET")
    input_password = (By.ID, "com.saucelabs.mydemoapp.android:id/passwordET")
    button_login = (By.ID, "com.saucelabs.mydemoapp.android:id/loginBtn")
    text_error = (By.ID, "com.saucelabs.mydemoapp.android:id/passwordErrorTV")

    def enter_username(self, username: str):
        self.send_keys_to_element(self.input_username, username)

    def enter_password(self, password: str):
        self.send_keys_to_element(self.input_password, password)

    def click_login(self):
        self.click_element(self.button_login)

    def get_error_message(self) -> str:
        return self.get_text(self.text_error)

    def is_login_page(self) -> bool:
        return self.is_element_visible(self.button_login)
