
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ManagerHomePage(BasePage):


    MANAGER_LINK = (By.LINK_TEXT, "Manager")
    NEW_CUSTOMER_LINK = (By.LINK_TEXT, "New Customer")


    def is_manager_link_displayed(self):
        return self.find_element(self.MANAGER_LINK).is_displayed()


    def is_new_customer_link_displayed(self):
        return self.find_element(self.NEW_CUSTOMER_LINK).is_displayed()


    def get_manager_page_title(self):
        return self.get_page_title()
