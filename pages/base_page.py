from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def _wait_visible(self, locator, wait_time: int):
        return WebDriverWait(self.driver, wait_time).until(
            EC.visibility_of_element_located(locator)
        )

    def click_element(self, locator, wait_time: int = 10):
        WebDriverWait(self.driver, wait_time).until(
            EC.element_to_be_clickable(locator)
        ).click()

    def click_element_by_index(self, locator, index: int, wait_time: int = 10):
        self._wait_visible(locator, wait_time)
        elements = self.driver.find_elements(*locator)
        elements[index].click()

    def send_keys_to_element(self, locator, keys: str, wait_time: int = 10):
        element = self._wait_visible(locator, wait_time)
        element.clear()
        element.send_keys(keys)

    def get_text(self, locator, wait_time: int = 10) -> str:
        return self._wait_visible(locator, wait_time).text

    def is_element_visible(self, locator, wait_time: int = 5) -> bool:
        try:
            self._wait_visible(locator, wait_time)
            return True
        except TimeoutException:
            return False
