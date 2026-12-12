from pages.page_manager import PageManager


class AuthService:
    def __init__(self, page_manager: PageManager):
        self.page_manager = page_manager

    def go_to_login_page(self):
        menu_page = self.page_manager.menu_page()
        menu_page.open_menu()
        menu_page.click_login()

    def login(self, username: str, password: str):
        self.go_to_login_page()
        login_page = self.page_manager.login_page()
        login_page.enter_username(username)
        login_page.enter_password(password)
        login_page.click_login()
