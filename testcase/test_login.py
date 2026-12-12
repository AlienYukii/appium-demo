import pytest

# Demo accounts shown on the app's own login screen
VALID_USERNAME = "bod@example.com"
LOCKED_USERNAME = "alice@example.com (locked out)"
PASSWORD = "10203040"


@pytest.mark.smoke
def test_open_login_page(page_manager, auth_service):
    auth_service.go_to_login_page()
    assert page_manager.login_page().is_login_page(), "未進入登入頁面"


@pytest.mark.smoke
def test_login_success(page_manager, auth_service):
    auth_service.login(VALID_USERNAME, PASSWORD)
    assert page_manager.products_page().is_products_page(), "登入後未回到商品頁"

    page_manager.menu_page().open_menu()
    assert page_manager.menu_page().is_logged_in(), "選單未顯示 Log Out"


def test_login_locked_user(page_manager, auth_service):
    auth_service.login(LOCKED_USERNAME, PASSWORD)
    assert (
        page_manager.login_page().get_error_message()
        == "Sorry this user has been locked out."
    )
