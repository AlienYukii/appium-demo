def test_submit_shipping_address(page_manager, auth_service, cart_service, checkout_service):
    auth_service.login("bod@example.com", "10203040")
    cart_service.add_product_to_cart(1)
    page_manager.header_page().click_cart_icon()

    cart_page = page_manager.cart_page()
    assert cart_page.is_cart_page(), "未進入購物車頁"
    cart_page.click_checkout_btn()

    shipping_address_page = page_manager.shipping_address_page()
    assert shipping_address_page.is_shipping_address_page(), "未進入地址頁"
    checkout_service.fill_shipping_address(
        full_name="Test User",
        address="1 Test Street",
        city="Taipei",
        zip_code="10000",
        country="Taiwan"
    )
    shipping_address_page.click_to_payment_btn()
    payment_page = page_manager.payment_page()
    assert payment_page.is_payment_page(), "未進入付款頁"
