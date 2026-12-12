import os
from pathlib import Path

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options

from pages.page_manager import PageManager
from services.auth_service import AuthService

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
