import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.manager_home_page import ManagerHomePage
from utils.config_reader import ConfigReader
from utils.excel_reader import ExcelReader


class TestGuru99Bank:

    def _login(self, driver):
        driver.get(ConfigReader.get_config("BASE_URL"))

        login_page = LoginPage(driver)
        credentials = ExcelReader.get_login_credentials("TestData.xlsx")

        login_page.enter_user_id(credentials["user_id"])
        login_page.enter_password(credentials["password"])
        assert login_page.find_element(
            login_page.USER_ID
        ).get_attribute("value") == credentials["user_id"]

        assert login_page.find_element(
            login_page.PASSWORD
        ).get_attribute("value") == credentials["password"]
        time.sleep(3)
        login_page.click_login()

        WebDriverWait(driver, 10).until(
            EC.title_is(ConfigReader.get_config("MANAGER_PAGE_TITLE"))
        )

        return ManagerHomePage(driver)

    def test_login_page_title(self, driver):
        driver.get(ConfigReader.get_config("BASE_URL"))

        login_page = LoginPage(driver)

        actual_title = login_page.get_login_page_title()
        expected_title = ConfigReader.get_config("LOGIN_PAGE_TITLE")

        print("Actual Page Title:", actual_title)

        assert actual_title == expected_title
        print("TC1: Login Page Title Validation Passed")

    def test_login_page_elements(self, driver):
        driver.get(ConfigReader.get_config("BASE_URL"))

        login_page = LoginPage(driver)

        assert login_page.find_element(login_page.USER_ID).is_displayed()
        assert login_page.find_element(login_page.PASSWORD).is_displayed()
        assert login_page.find_element(login_page.LOGIN_BUTTON).is_displayed()
        assert login_page.find_element(login_page.RESET_BUTTON).is_displayed()

    def test_successful_login(self, driver):
        manager_page = self._login(driver)

        assert manager_page.get_manager_page_title() == ConfigReader.get_config("MANAGER_PAGE_TITLE")

    def test_manager_page_title(self, driver):
        manager_page = self._login(driver)

        assert manager_page.get_manager_page_title() == ConfigReader.get_config("MANAGER_PAGE_TITLE")

    def test_manager_page_links(self, driver):
        manager_page = self._login(driver)

        assert manager_page.is_manager_link_displayed()
        assert manager_page.is_new_customer_link_displayed()
