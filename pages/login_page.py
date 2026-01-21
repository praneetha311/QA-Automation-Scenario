from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    username = (By.ID, "username")
    password = (By.ID, "password")
    login_btn = (By.CSS_SELECTOR, "button.radius")
    message = (By.ID, "flash")

    def load(self, url):
        self.driver.get(url)

    def login(self, user, pwd):
        self.wait.until(EC.visibility_of_element_located(self.username)).clear()
        self.driver.find_element(*self.username).send_keys(user)

        self.driver.find_element(*self.password).clear()
        self.driver.find_element(*self.password).send_keys(pwd)

        self.driver.find_element(*self.login_btn).click()

    def get_message(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.message)
        ).text
