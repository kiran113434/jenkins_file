import time

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from selenium.webdriver.common.by import By
from selenium.webdriver.ie.service import Service
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

options=Options()
options.add_argument("--start-maximized")

#for headless and jenkins
options.add_argument("--no-sandbox")
options.add_argument("--headless=new")
options.add_argument("--disable-dev-shm-usage")


service= Service(r"C:\Users\acer\Downloads\chromedriver-win64 (1)\chromedriver-win64\chromedriver.exe")
driver= webdriver.Chrome(service=service, options=options)
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
wait=WebDriverWait(driver,10)
Logo=wait.until(EC.presence_of_element_located((By.XPATH,"//div[@class='orangehrm-login-logo' ] ")))
Username=wait.until(EC.presence_of_element_located((By.XPATH,"//input[@placeholder='Username']")))
Username.clear()
Username.send_keys("Admin")
Password=wait.until(EC.presence_of_element_located((By.XPATH,"//input[@placeholder='Password']")))
Password.clear()
Password.send_keys("admin123")
Login=wait.until(EC.element_to_be_clickable((
    By.XPATH,"//button[@type='submit']"
)))







