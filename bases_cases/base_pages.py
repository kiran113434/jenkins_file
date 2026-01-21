from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import allure
import os
class BasePage:
    def __init__(self,driver):
        self.driver=driver
        self.wait=WebDriverWait(driver,10)
    @allure.step("Click on element with xpath:{xpath}")
    def click_element(self,xpath):
        try:
            element=self.wait.until(EC.element_to_be_clickable((By.XPATH,xpath)))
            assert element.is_displayed(),f"Element with xpath {xpath} is not visible"
            element.click()

        except Exception as e:

            self.take_screenshot(f"click_failure_")
            raise e


    @allure.step("Send keys '{keys}' to element with xpath: {xpath}")
    def send_keys_to_element(self,xpath,keys):
        try:
            element=self.wait.until(EC.visibility_of_element_located((By.XPATH,xpath)))
            assert element.is_enabled(),f"element is xpath is not enabled"
            element.click()
            element.send_keys(keys)
        except Exception as e:
            self.take_screenshot(f"send_keys_failure")
            raise e

    # def get_element(self,driver,xpath):
    #     element=wait.until(EC.visibility_of_element_located())

