from appium.webdriver.common.appiumby import AppiumBy as By

from pages.base_page import BasePage


class ProductsPage(BasePage):
    list_products = (By.ID, "com.saucelabs.mydemoapp.android:id/productRV")

    def is_products_page(self) -> bool:
        return self.is_element_visible(self.list_products)
