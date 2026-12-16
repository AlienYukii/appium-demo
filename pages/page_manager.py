from pages.aos.login_page import LoginPage
from pages.aos.menu_page import MenuPage
from pages.aos.header_page import HeaderPage
from pages.aos.products_page import ProductsPage
from pages.aos.product_detail_page import ProductDetailPage
from pages.aos.cart_page import CartPage
from pages.aos.shipping_address_page import ShippingAddressPage
from pages.aos.payment_page import PaymentPage
from pages.aos.review_order_page import ReviewOrderPage
from pages.aos.checkout_complete_page import CheckoutCompletePage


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

    def product_detail_page(self) -> ProductDetailPage:
        return ProductDetailPage(self.driver)

    def cart_page(self) -> CartPage:
        return CartPage(self.driver)

    def shipping_address_page(self) -> ShippingAddressPage:
        return ShippingAddressPage(self.driver)

    def payment_page(self) -> PaymentPage:
        return PaymentPage(self.driver)

    def review_order_page(self) -> ReviewOrderPage:
        return ReviewOrderPage(self.driver)

    def checkout_complete_page(self) -> CheckoutCompletePage:
        return CheckoutCompletePage(self.driver)
