from pages.page_manager import PageManager


class CartService:
    def __init__(self, page_manager: PageManager):
        self.page_manager = page_manager

    def add_product_to_cart(self, quantity: int):
        self.page_manager.products_page().click_product()
        detail_page = self.page_manager.product_detail_page()
        detail_page.increase_quantity_to(quantity)
        detail_page.click_add_to_cart_btn()
