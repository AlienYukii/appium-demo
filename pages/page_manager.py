from pages.aos.login_page import LoginPage
from pages.aos.menu_page import MenuPage
from pages.aos.header_page import HeaderPage
from pages.aos.products_page import ProductsPage


class PageManager:
    def __init__(self, driver):
        self.driver = driver

    def login_page(self) -> LoginPage:
        return LoginPage(self.driver)

    def menu_page(self) -> MenuPage:
        return MenuPage(self.driver)

    def products_page(self) -> ProductsPage:
        return ProductsPage(self.driver)

    def header_page(self) -> HeaderPage:
        return HeaderPage(self.driver)