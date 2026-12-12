from appium.webdriver.common.appiumby import AppiumBy as By

from pages.base_page import BasePage


class MenuPage(BasePage):
    button_menu = (By.ACCESSIBILITY_ID, "View menu")
    item_login = (By.ACCESSIBILITY_ID, "Login Menu Item")
    item_logout = (By.ACCESSIBILITY_ID, "Logout Menu Item")

    def open_menu(self):
        self.click_element(self.button_menu)

    def click_login(self):
        self.click_element(self.item_login)

    def is_logged_in(self) -> bool:
        return self.is_element_visible(self.item_logout)
