import os
from pathlib import Path

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from pytest_html import extras
from selenium.common.exceptions import WebDriverException

from pages.page_manager import PageManager
from services.auth_service import AuthService
from services.cart_service import CartService
from services.checkout_service import CheckoutService

APP_PATH = Path(__file__).parent / "apps" / "mda.apk"
APPIUM_URL = os.environ.get("APPIUM_URL", "http://127.0.0.1:4723")


@pytest.fixture
def driver():
    options = UiAutomator2Options()
    options.app = str(APP_PATH)
    options.app_wait_activity = "*"
    options.auto_grant_permissions = True
    if os.environ.get("DEVICE_UDID"):
        options.udid = os.environ["DEVICE_UDID"]

    app_driver = webdriver.Remote(APPIUM_URL, options=options)
    yield app_driver
    app_driver.quit()


@pytest.fixture
def page_manager(driver):
    return PageManager(driver)


@pytest.fixture
def auth_service(page_manager):
    return AuthService(page_manager)


@pytest.fixture
def cart_service(page_manager):
    return CartService(page_manager)

@pytest.fixture
def checkout_service(page_manager):
    return CheckoutService(page_manager)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when != "call" or not report.failed:
        return

    app_driver = item.funcargs.get("driver")
    if app_driver is None:
        return

    try:
        screenshot = app_driver.get_screenshot_as_base64()
    except WebDriverException:
        return
    report.extras = [*getattr(report, "extras", []), extras.png(screenshot)]
