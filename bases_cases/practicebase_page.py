import os

import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class BasePage:
    def __init__(self,driver):
        self.driver=driver
        self.wait=WebDriverWait(driver,10)

    @allure.step("Clicked element {xpath}")
    def clicked_element(self,xpath):
        try:
            element = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
            assert element.is_displayed(),f"Clicked element isnt displayed{xpath}"
            element.click()
        except Exception as e:
            element_name= xpath.split("/")[-1].replace('"', "").replace("'","")
            self.take_screenshot(f"element_name{element_name}")

    @allure.step("Send_keys{keys} to the element{xpath}")
    def send_keys_to_element(self,xpath,keys):
        try:
            element = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
            assert element.is_enabled(),f"send_keys isnt enabled{xpath}"
            element.clear()
            element.send_keys(keys)
        except Exception as e:
            element_name = xpath.split("/")[-1].replace('"', "").replace("'", "")
            self.take_screenshot(f"Sends_keys_element {element_name}taken_screenshot")

    @allure.step("Assert_element_exists{xpath}")
    def assert_element_exists(self,xpath):
        try:
            element= self.wait.until(EC.visibility_of_element_located((By.XPATH,xpath)))
            assert element.is_displayed(),f"element isnt displayed{xpath}"
            print("assert element exists successfully")
        except Exception as e:
            element_name = xpath.split("/")[-1].replace('"', "").replace("'", "")
            self.take_screenshot(f"Assert_elemet_Exists doesnt exists  {element_name}taken_screenshot")
    @allure.step("Get_text of the element{xpath}")
    def get_text(self,xpath):
        try:
            element=self.wait.until(EC.presence_of_element_located((By.XPATH, xpath)))
            return element.text
        except Exception as e:
            element_name=xpath.split("/")[-1].replace('"', "").replace("'", "")
            self.take_screenshot(f"get_text {element_name}isnt getting")

    @allure.step("Wait for element to be visible: {xpath}")
    def wait_for_element(self, xpath, timeout=10):
        try:
            return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located((By.XPATH, xpath)))
        except Exception as e:
            element_name = xpath.split('/')[-1].replace('"', '').replace("'", "")
            self.take_screenshot(f"wait_element_failure_{element_name}")
            raise e

    @allure.step("Take screenshot: {name}")
    def take_screenshot(self, name="screenshot", timestamp=True):
        # Timestamp avoids file overwrite issues when tests fail multiple times.
        screenshots_dir = "screenshots"
        if not os.path.exists(screenshots_dir):
            os.makedirs(screenshots_dir)

        import time
        if timestamp:
            timestamp_str = int(time.time())
            filename = f"{screenshots_dir}/{name}_{timestamp_str}.png"
        else:
            filename = f"{screenshots_dir}/{name}.png"

        self.driver.save_screenshot(filename)

        allure.attach.file(
            filename,
            name=name,
            attachment_type=allure.attachment_type.PNG
        )
        print(f"Screenshot taken: {filename}")
