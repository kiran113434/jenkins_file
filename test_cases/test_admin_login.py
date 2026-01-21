

import pytest
from selenium.webdriver.chrome import webdriver
from selenium.webdriver.common.by import By

from bases_cases.base_pages import Login_Admin_Pages


class Test_01_Admin_login:
    admin_page_url="https://www.daraz.com.np/#?"
    username=""
    password=""
    invalid_username="asdds@gmail.com"

    def test_title_verification(self):
        self.driver=webdriver.Chrome()
        self.driver.get(self.admin_page_url)
        act_title=self.driver.title
        exp_title="Your store.login"
        if act_title == exp_title:
            assert True
            self.driver.close()
        else:
            self.driver.close()
            assert False

    def test_valid_admin_login(self): #to verify if the logged in successful and enter in dashbaord or not
        self.driver = webdriver.Chrome()
        self.driver.get(self.admin_page_url)
        self.admin_lp= Login_Admin_Pages()
        self.admin_lp.enter_username(self.username)
        self.admin_lp.enter_password(self.password)
        self.admin_lp.click_login()
        act_dashboard_text=self.driver.find_element(By.XPATH)
        if act_dashboard_text =="DASHBOARD":
            assert True
            self.driver.close()
        else:
            self.driver.close()
            assert False

    # def test_invalid_admin_login(self):  # to verify if the logged in successful and enter in dashbaord or not
    #             self.driver = webdriver.Chrome()
    #             self.driver.get(self.admin_page_url)
    #             self.admin_lp = Login_Admin_Pages()
    #             self.admin_lp.enter_username(self.invalid_username)
    #             self.admin_lp.enter_password(self.password)
    #             self.admin_lp.click_login()
    #             error_message = self.driver.find_element(By.XPATH)
    #             if error_message == "DASHBOARD":
    #                 assert True
    #                 self.driver.close()
    #             else:
    #                 self.driver.close()
    #                 assert False





