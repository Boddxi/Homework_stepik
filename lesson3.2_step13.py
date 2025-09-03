from selenium import webdriver
from selenium.webdriver.common.by import By
import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time



class TestAbs(unittest.TestCase):
    def test_new1(self):
        browser = webdriver.Chrome()
        browser.get('http://suninjuly.github.io/registration1.html')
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

    def test_new2(self):
        browser = webdriver.Chrome()
        browser.get('http://suninjuly.github.io/registration2.html')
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

if __name__ == "__main__":
    unittest.main()



# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import time
#
# try:
#     browser = webdriver.Chrome()
#     browser.get('http://suninjuly.github.io/registration1.html')
#
#     input1 = browser.find_element(By.XPATH, '(//*[@class="form-control first"])[1]')
#     input1.send_keys("Yul")
#     input2 = browser.find_element(By.XPATH, '(//*[@class="form-control second"])[1]')
#     input2.send_keys("SM")
#     input3 = browser.find_element(By.CSS_SELECTOR, "[class='form-control third']")
#     input3.send_keys("mail")
#     input4 = browser.find_element(By.XPATH, '(//*[@class="form-control first"])[2]')
#     input4.send_keys("adress")
#     input5 = browser.find_element(By.XPATH, '(//*[@class="form-control second"])[2]')
#     input5.send_keys("phone")
#
#     button = browser.find_element(By.XPATH, '//button[@type="submit"]')
#     button.click()
#
# finally:
#     time.sleep(30)
#     browser.quit()
