
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):


    USER_ID = (By.NAME, "uid")
    PASSWORD = (By.NAME, "password")
    LOGIN_BUTTON = (By.NAME, "btnLogin")
    RESET_BUTTON = (By.NAME, "btnReset")


    def enter_user_id(self, user_id):
        self.enter_text(self.USER_ID, user_id)


    def enter_password(self, password):
        self.enter_text(self.PASSWORD, password)


    def click_login(self):
        self.click_element(self.LOGIN_BUTTON)


    def click_reset(self):
        self.click_element(self.RESET_BUTTON)


    def get_login_page_title(self):
        return self.get_page_title()
