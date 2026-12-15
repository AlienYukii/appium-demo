import pytest


def test_open_product_detail(page_manager):
    page_manager.products_page().click_product()
    assert page_manager.product_detail_page().is_product_detail_page(), "未進入商品頁"