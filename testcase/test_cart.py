import pytest


def test_open_product_detail(page_manager):
    page_manager.products_page().click_product()
    assert page_manager.product_detail_page().is_product_detail_page(), "未進入商品頁"

def test_add_to_cart_updates_count(page_manager):
    quantity = 3

    page_manager.products_page().click_product()
    detail_page = page_manager.product_detail_page()
    detail_page.increase_quantity_to(quantity)
    detail_page.click_add_to_cart_btn()
    assert page_manager.header_page().get_cart_icon_amount() == quantity, "購物車數量有誤"