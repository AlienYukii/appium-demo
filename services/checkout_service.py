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

    def fill_payment_info(self, full_name: str, card_number: str, expiration_date: str, cvv: str):
        payment_page = self.page_manager.payment_page()
        payment_page.enter_full_name(full_name)
        payment_page.enter_card_number(card_number)
        payment_page.enter_expiration_date(expiration_date)
        payment_page.enter_cvv(cvv)