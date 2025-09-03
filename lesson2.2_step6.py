from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

try:
    browser = webdriver.Chrome()
    browser.get('https://suninjuly.github.io/execute_script.html')


    def calc(x):
        return str(math.log(abs(12 * math.sin(int(x)))))

    x_element = browser.find_element(By.ID,'input_value')
    x = x_element.text
    y = calc(x)

    input1 = browser.find_element(By.ID, 'answer')
    input1.send_keys(y)
    button_checkbox = browser.find_element(By.ID, 'robotCheckbox').click()
    button_radiobutton = browser.find_element(By.ID, 'robotsRule')
    browser.execute_script("return arguments[0].scrollIntoView(true);", button_radiobutton)
    button_radiobutton.click()

    button = browser.find_element(By.CSS_SELECTOR, '[class="btn btn-primary"]')
    button.click()


finally:
    time.sleep(30)
    browser.quit()

# browser.execute_script("return arguments[0].scrollIntoView(true);", button_radiobutton)
# В метод execute_script мы передали текст js-скрипта и найденный элемент button,
# к которому нужно будет проскроллить страницу.
# После выполнения кода элемент button должен оказаться в верхней части страницы.


# Также можно проскроллить всю страницу целиком на строго заданное количество пикселей.
# Эта команда проскроллит страницу на 100 пикселей вниз:
# browser.execute_script("window.scrollBy(0, 100);")

# Подробнее о методе см https://developer.mozilla.org/ru/docs/Web/API/Element/scrollIntoView
