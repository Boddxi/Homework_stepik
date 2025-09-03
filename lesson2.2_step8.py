from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math
import os

try:
    browser = webdriver.Chrome()
    browser.get('http://suninjuly.github.io/file_input.html')

    firstname = browser.find_element(By.NAME, 'firstname').send_keys('Yul')
    lastname = browser.find_element(By.NAME, 'lastname').send_keys('Petrova')
    email = browser.find_element(By.NAME, 'email').send_keys('j@ya.ru')

    current_dir = os.path.abspath(os.path.dirname(__file__))  # получаем путь к директории текущего исполняемого файла
    file_path = os.path.join(current_dir, '1.txt')  # добавляем к этому пути имя файла
    input1 = browser.find_element(By.ID,'file').send_keys(file_path)


    button = browser.find_element(By.CSS_SELECTOR, '[class="btn btn-primary"]')
    button.click()


finally:
    time.sleep(30)
    browser.quit()

# Подробнее о методах модуля os можете почитать самостоятельно в документации:
# https://docs.python.org/3/library/os.path.html