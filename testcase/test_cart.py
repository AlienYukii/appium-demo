def test_open_product_detail(page_manager):
    page_manager.products_page().click_product()
    assert page_manager.product_detail_page().is_product_detail_page(), "未進入商品頁"


def test_add_to_cart_updates_count(page_manager, cart_service):
    quantity = 3

    cart_service.add_product_to_cart(quantity)
    assert page_manager.header_page().get_cart_icon_amount() == quantity, "購物車數量有誤"


def test_cart_shows_added_product(page_manager, cart_service):
    product_name = "Sauce Labs Backpack"
    quantity = 2

    cart_service.add_product_to_cart(quantity)
    page_manager.header_page().click_cart_icon()

    cart_page = page_manager.cart_page()
    assert cart_page.is_cart_page(), "未進入購物車頁"
    assert cart_page.get_cart_item_name() == product_name, "購物車品項不正確"
    assert cart_page.get_cart_item_quantity() == quantity, "購物車數量不正確"

def test_cart_remove_product(page_manager, cart_service):
    product_name = "Sauce Labs Backpack"
    quantity = 3

    cart_service.add_product_to_cart(quantity)
    page_manager.header_page().click_cart_icon()
    
    cart_page = page_manager.cart_page()
    assert cart_page.is_cart_page(), "未進入購物車"
    assert cart_page.get_cart_item_name() == product_name, "購物車品項不正確"
    assert cart_page.get_cart_item_quantity() == quantity, "購物車數量不正確"
    
    cart_page.click_remove_btn()
    assert cart_page.is_cart_empty(), "未成功移除商品"

