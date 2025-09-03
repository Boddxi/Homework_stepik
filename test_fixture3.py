import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

link = "http://selenium1py.pythonanywhere.com/"


@pytest.fixture
def browser():
    print("\nstart browser for test..")
    browser = webdriver.Chrome()
    yield browser
    # этот код выполнится после завершения теста
    print("\nquit browser..")
    browser.quit()


class TestMainPage1():
    # вызываем фикстуру в тесте, передав ее как параметр
    def test_guest_should_see_login_link(self, browser):
        browser.get(link)
        browser.find_element(By.CSS_SELECTOR, "#login_link")

    def test_guest_should_see_basket_link_on_the_main_page(self, browser):
        browser.get(link)
        browser.find_element(By.CSS_SELECTOR, ".basket-mini .btn-group > a")

# Фикстуры включают в себя необязательный параметр под названием scope, который определяет,
# как часто фикстура получает setup и teardown. Параметр scope для @pytest.fixture(scope='function', autouse=False)
# может иметь значения функции, класса, модуля или сессии. Scope по умолчанию — это функция.
#
# Краткое описание каждого значения Scope:
# scope='function'
# Выполняется один раз для каждой функции теста. Часть setup запускается перед каждым тестом с помощью fixture.
# Часть teardown запускается после каждого теста с использованием fixture. Это область используемая по умолчанию,
# если параметр scope не указан.
#
# scope='class'
# Выполняется один раз для каждого тестового класса, независимо от количества тестовых методов в классе.
#
# scope='module'
# Выполняется один раз для каждого модуля, независимо от того, сколько тестовых функций или методов или других фикстур
# при использовании модуля.
#
# scope='session'
# Выполняется один раз за сеанс. Все методы и функции тестирования, использующие фикстуру области сеанса,
# используют один вызов setup и teardown.
#
# Параметр autouse по умолчанию - это False , в этом случае фикстуру необходимо вызвать вручную.
# При autouse=True фикстура будет вызываться автоматически с периодичностью, указанной в параметре scope. Например:
#
# @pytest.fixture(scope='module', autouse=True)
# def print_text():
#     print('Начало работы фикстуры')
#     yield
#     print('Завершение работы фикстуры')
# Фикстура без вызова запустится в начале модуля,
# выведет сообщение о начале своей работы,
# передаст выполнение тестам,
# по завершению работы всего кода в модуле сообщит, что завершает работу.