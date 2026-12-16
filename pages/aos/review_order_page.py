from appium.webdriver.common.appiumby import AppiumBy as By

from pages.base_page import BasePage


class ReviewOrderPage(BasePage):
    list_order_items = (By.ID, "com.saucelabs.mydemoapp.android:id/placeOrderRV")
    order_item_name = (By.ID, "com.saucelabs.mydemoapp.android:id/titleTV")
    item_count = (By.ID, "com.saucelabs.mydemoapp.android:id/itemNumberTV")
    total_amount = (By.ID, "com.saucelabs.mydemoapp.android:id/totalAmountTV")
    place_order_btn = (By.ID, "com.saucelabs.mydemoapp.android:id/paymentBtn")

    def is_review_order_page(self) -> bool:
        return self.is_element_visible(self.list_order_items)

    def get_order_item_name(self) -> str:
        return self.get_text(self.order_item_name)

    def get_item_count(self) -> str:
        return self.get_text(self.item_count)

    def get_total_amount(self) -> str:
        return self.get_text(self.total_amount)

    def click_place_order_btn(self):
        self.click_element(self.place_order_btn)
