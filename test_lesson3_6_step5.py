from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import math
from time import sleep


# Scope в Pytest используется для определения времени жизни фикстур, то есть того, сколько раз они будут созданы и использованы в течение выполнения тестов.
# Pytest поддерживает четыре разных уровня scope:
# Function. Фикстура будет создаваться заново для каждой тестовой функции.
# Class. Фикстура будет создана один раз для каждого класса тестов.
# Module. Фикстура будет создана один раз для всего модуля тестов.
# Session. Фикстура будет создана один раз для всего сеанса выполнения тестов.

@pytest.fixture(scope="function")
def browser():
    browser = webdriver.Chrome()
    yield browser
    browser.quit()


# @pytest.fixture()
# def qqq():
#     browser = webdriver.Chrome()
#     browser.get('https://stepik.org/lesson/236895/step/1')
#     input1 = WebDriverWait(browser,10).until(ES.element_to_be_clickable((By.ID, 'ember459')))
#     input1.click()
#     input2 = browser.find_element(By.ID, 'id_login_email').send_keys("julieta-petrova@yandex.ru")
#     input3 = browser.find_element(By.ID, "id_login_password").send_keys("bnfkbzhbv")
#     button = browser.find_element(By.XPATH, '//*[contains(@class,"sign-form__btn")]').click()
#     time.sleep(5)
#     return qqq


@pytest.mark.parametrize('links',
                         [
                            "https://stepik.org/lesson/236895/step/1",
                            "https://stepik.org/lesson/236896/step/1",
                            "https://stepik.org/lesson/236897/step/1",
                            "https://stepik.org/lesson/236898/step/1",
                            "https://stepik.org/lesson/236899/step/1",
                            "https://stepik.org/lesson/236903/step/1",
                            "https://stepik.org/lesson/236904/step/1",
                            "https://stepik.org/lesson/236905/step/1"
                         ])

class TestMain():

    def test_www(self,browser,links):
        link = links
        browser.get(link)
        input1 = WebDriverWait(browser, 10).until(EC.element_to_be_clickable((By.ID, 'ember459')))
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
    if __name__ == "__main__":
        pytest.main()

