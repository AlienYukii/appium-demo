from appium.webdriver.common.appiumby import AppiumBy as By

from pages.base_page import BasePage


class ProductDetailPage(BasePage):
    list_colors = (By.ID, "com.saucelabs.mydemoapp.android:id/colorRV")

    def is_product_detail_page(self) -> bool:
        return self.is_element_visible(self.list_colors)
