from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

try:
    browser = webdriver.Chrome()
    browser.get('https://suninjuly.github.io/selects1.html')




    a = browser.find_element(By.ID,'num1').text
    b = browser.find_element(By.ID,'num2').text
    c = int(a)+int(b)



    input1 = browser.find_element(By.ID, 'dropdown').click()
    input2 = browser.find_element(By.CSS_SELECTOR, f"[value='{c}']").click()

    button = browser.find_element(By.CSS_SELECTOR, '[class="btn btn-default"]').click()


finally:
    time.sleep(30)
    browser.quit()
