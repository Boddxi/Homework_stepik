from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

browser = webdriver.Chrome()

try:
    link = "http://suninjuly.github.io/registration1.html"
    # link = "http://suninjuly.github.io/registration2.html"
    browser = webdriver.Chrome()
    browser.get(link)
    input1 = browser.find_element(By.XPATH, '(//*[@class="form-control first"])[1]')
    input1.send_keys("Yul")
    input2 = browser.find_element(By.CSS_SELECTOR, '[placeholder="Input your last name"]')
    input2.send_keys("SM")
    input3 = browser.find_element(By.CSS_SELECTOR, "[class='form-control third']")
    input3.send_keys("mail")
    input4 = browser.find_element(By.CSS_SELECTOR, '[placeholder="Input your address:"]')
    input4.send_keys("adress")
    input5 = browser.find_element(By.CSS_SELECTOR, '[placeholder="Input your phone:"]')
    input5.send_keys("phone")
    button = browser.find_element(By.XPATH, '//button[@type="submit"]')
    button.click()
    header = browser.find_element(By.CSS_SELECTOR, '[class="container"]')
    assert header.text == 'Congratulations! You have successfully registered!'

finally:
    time.sleep(10)
    browser.quit()

