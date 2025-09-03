from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import math

@pytest.fixture()
def browser():
    browser = webdriver.Chrome()
    return browser

def test_qqq(browser):
    browser.get('https://stepik.org/lesson/236904/step/1')
    input1 = WebDriverWait(browser,10).until(EC.element_to_be_clickable((By.ID, 'ember459')))
    input1.click()
    input2 = browser.find_element(By.ID, 'id_login_email').send_keys("julieta-petrova@yandex.ru")
    input3 = browser.find_element(By.ID, "id_login_password").send_keys("bnfkbzhbv")
    button = browser.find_element(By.XPATH, '//*[contains(@class,"sign-form__btn")]').click()
    time.sleep(5)
    button1 = browser.find_element(By.CSS_SELECTOR, '.textarea').send_keys(str(math.log(int(time.time()))))
    button2 = WebDriverWait(browser, 5).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[class = "submit-submission"]'))).click()
    time.sleep(5)
    check = browser.find_element(By.CSS_SELECTOR, '[class = "smart-hints__hint"]').text
    print(check)
    time.sleep(5)
    assert 'Correct!' == check
    #
    # button1 = browser.find_element(By.CSS_SELECTOR, '.textarea').send_keys(1)
    # time.sleep(5)
    # button2 = WebDriverWait(browser, 5).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[class = "submit-submission"]'))).click()
    # time.sleep(5)
    # check = browser.find_element(By.CSS_SELECTOR, '[class = "smart-hints__hint"]').text
    # print(check)
    # time.sleep(5)

    # browser.find_element(By.CSS_SELECTOR,'[class|="again"]').click()
    # WebDriverWait(browser, 10).until(EC.alert_is_present())
    # confirm = browser.switch_to.alert
    # browser.find_element(By.XPATH, '(//*[@type="button"])[16]').click()
    # # time.sleep(5)
    # # confirm.accept()
    # # time.sleep(5)
    # button1 = browser.find_element(By.CSS_SELECTOR, '.textarea').send_keys(2)
    # time.sleep(5)
    # button2 = WebDriverWait(browser, 5).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[class = "submit-submission"]'))).click()
    # time.sleep(5)




