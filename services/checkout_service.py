from pages.page_manager import PageManager


class CheckoutService:
    def __init__(self, page_manager: PageManager):
        self.page_manager = page_manager

    def fill_shipping_address(self, full_name: str, address: str, city: str, zip_code: str, country: str):
        shipping_address_page = self.page_manager.shipping_address_page()
        shipping_address_page.enter_full_name(full_name)
        shipping_address_page.enter_address(address)
        shipping_address_page.enter_city(city)
        shipping_address_page.enter_zip_code(zip_code)
        shipping_address_page.enter_country(country)