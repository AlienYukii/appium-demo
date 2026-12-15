from appium.webdriver.common.appiumby import AppiumBy as By

from pages.base_page import BasePage


class ProductsPage(BasePage):
    list_products = (By.ID, "com.saucelabs.mydemoapp.android:id/productRV")
    sort_icon = (By.ID, "com.saucelabs.mydemoapp.android:id/sortIV")
    product_image = (By.ID, "com.saucelabs.mydemoapp.android:id/productIV")

    def is_products_page(self) -> bool:
        return self.is_element_visible(self.list_products)

    def click_sort_icon(self):
        self.click_element(self.sort_icon)

    def click_product(self, index: int = 0):
        self.click_element_by_index(self.product_image, index)
