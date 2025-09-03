from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math



try:
    browser = webdriver.Chrome()
    browser.get('https://suninjuly.github.io/math.html')


    def calc(x):
        return str(math.log(abs(12 * math.sin(int(x)))))

    x_element = browser.find_element(By.ID,'input_value')
    print(x_element)
    x = x_element.text
    print(x)
    y = calc(x)

    input1 = browser.find_element(By.ID, 'answer')
    input1.send_keys(y)
    button_checkbox = browser.find_element(By.ID, 'robotCheckbox').click()
    button_radiobutton = browser.find_element(By.ID, 'robotsRule').click()
    button = browser.find_element(By.CSS_SELECTOR, '[class="btn btn-default"]').click()


finally:
    time.sleep(30)
    browser.quit()
