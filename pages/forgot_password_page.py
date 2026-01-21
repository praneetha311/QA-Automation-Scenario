from selenium.webdriver.common.by import By

class ForgotPasswordPage:

    def __init__(self, driver):
        self.driver = driver

    email = (By.ID, "email")
    submit_btn = (By.ID, "form_submit")
    header = (By.TAG_NAME, "h1")

    def load(self, url):
        self.driver.get(url)

    def submit_email(self, email_id):
        self.driver.find_element(*self.email).send_keys(email_id)
        self.driver.find_element(*self.submit_btn).click()

    def get_message(self):
        return self.driver.find_element(*self.header).text
