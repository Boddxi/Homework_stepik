from selenium import webdriver
from selenium.webdriver.common.by import By
link = "http://selenium1py.pythonanywhere.com/"


class TestMainPage1():

    @classmethod
    def setup_class(self):
        print("\nstart browser for test suite..")
        self.browser = webdriver.Chrome()

    @classmethod
    def teardown_class(self):
        print("quit browser for test suite..")
        self.browser.quit()

    def test_guest_should_see_login_link(self):
        self.browser.get(link)
        self.browser.find_element(By.CSS_SELECTOR, "#login_link")

    def test_guest_should_see_basket_link_on_the_main_page(self):
        self.browser.get(link)
        self.browser.find_element(By.CSS_SELECTOR, ".basket-mini .btn-group > a")


class TestMainPage2():

    def setup_method(self):
        print("start browser for test..")
        self.browser = webdriver.Chrome()

    def teardown_method(self):
        print("quit browser for test..")
        self.browser.quit()

    def test_guest_should_see_login_link(self):
        self.browser.get(link)
        self.browser.find_element(By.CSS_SELECTOR, "#login_link")

    def test_guest_should_see_basket_link_on_the_main_page(self):
        self.browser.get(link)
        self.browser.find_element(By.CSS_SELECTOR, ".basket-mini .btn-group > a")


# Статья на тему:
# https://tproger.ru/articles/pytest-fikstury-na-chelovecheskom

# Итак у нас есть 2 класса.
# class TestMainPage1() и class TestMainPage2():
# В них объявлены функции с РАЗНЫМИ именами.
# В классе class TestMainPage1()  функции называются def setup_CLASS(self): и тд,  у всех в конце слово CLASS.
# У класса class TestMainPage2(): def setup_METHOD(self): и другие функции в конце которых стоят METHOD.
# Итак, в данном примере самой фикстурой является название функции внутри класса.
# Когда pytest находит функцию def setup_CLASS(self) он применят эту фунцию перед тестами всего класса,
# так как слово класс стоит так же, как def teardown_class(self): он применит эту фунцию после выполнения всех
# функций класса.(setup / teardown ключевые слова)

# А вот во втором классе у нас стоит слово METHOD в названии функции.Значит он будет применять(setup / teardown
# функции к каждой функции класса....
#
# строчка с @ classmethod не несет практического применения(если вы ее удалите и запустите тесты ничего не изменится,
# она была нужна чтобы обратить ваше внимание

# Методы setUp() и tearDown() используются при запуске тестов.
# SetUp() — вызывается перед запуском теста. Как правило, используется для подготовки окружения для теста.
# TearDown() — вызывается после завершения работы теста. Используется для «приборки» за тестом.
# Методы setUp() и tearDown() вызываются для всех тестов в рамках класса, в котором они переопределены. По умолчанию эти методы ничего не делают.

# - метод - в данном случае это кусочек кода, который выделен, как отдельная конструкция и выполняет некое действие.
# Например, def calc() простейший метод, который считает значение. Вместо того, чтобы каждый раз писать в коде формулу для расчёта,
# мы один раз написали метод и в нужных местах его вызываем. Теперь, если вдруг формула меняется, мы не ищем все её вхождения в коде, а меняем только один метод.
# - класс - объединяет несколько методов по какому-то признаку. Например, мы тестируем на одной странице два разных функционала.
# Возможно, будет удобно сделать для них два класса.
# - фикстура - это метод, который позволяет подготовить данные для тестов (открыть браузер, например).
# От обычных методов отличается только тем, что помечен как фикстура.
# - декоратор - это метка. Они бывают разные. Как правило, они позволяют определить порядок выполнения для метода
# (не в смысле каким по очереди он будет, а как именно будет выполняться). Но про это лучше поискать дополнительную информацию.