import pytest


SHIPPING_ADDRESS = {
    "full_name": "Test User",
    "address": "1 Test Street",
    "city": "Taipei",
    "zip_code": "10000",
    "country": "Taiwan",
}

CREDIT_CARD_INFO = {
    "full_name": "Test User",
    "card_number": "4111111111111111",
    "expiration_date": "1230",
    "cvv": "123"
}

UNIT_PRICE = 29.99
SHIPPING_FEE = 5.99
QUANTITY = 2

TOTAL_AMOUNT = UNIT_PRICE * QUANTITY + SHIPPING_FEE


@pytest.mark.smoke
def test_place_order(page_manager, auth_service, cart_service, checkout_service):
    auth_service.login("bod@example.com", "10203040")
    cart_service.add_product_to_cart(QUANTITY)
    page_manager.header_page().click_cart_icon()

    cart_page = page_manager.cart_page()
    assert cart_page.is_cart_page(), "未進入購物車頁"
    cart_page.click_checkout_btn()

    shipping_address_page = page_manager.shipping_address_page()
    assert shipping_address_page.is_shipping_address_page(), "未進入地址頁"
    checkout_service.fill_shipping_address(**SHIPPING_ADDRESS)
    shipping_address_page.click_to_payment_btn()
    
    payment_page = page_manager.payment_page()
    assert payment_page.is_payment_page(), "未進入付款頁"
    checkout_service.fill_payment_info(**CREDIT_CARD_INFO)
    payment_page.click_review_order_btn()
    review_order_page = page_manager.review_order_page()
    assert review_order_page.is_review_order_page(), "未進入確認訂單頁"
    assert review_order_page.get_order_item_name() == "Sauce Labs Backpack", "訂單品項不正確"
    assert review_order_page.get_total_amount() == f"$ {TOTAL_AMOUNT:.2f}", "訂單總金額不正確"
    review_order_page.click_place_order_btn()
    
    assert page_manager.checkout_complete_page().is_checkout_complete_page(), "未進入完成頁"
    
