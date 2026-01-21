from pages.forgot_password_page import ForgotPasswordPage
from utils.config import FORGOT_PASSWORD_URL

def test_forgot_password_flow(driver):
    forgot = ForgotPasswordPage(driver)
    forgot.load(FORGOT_PASSWORD_URL)

    forgot.submit_email("test@example.com")

    assert "Internal Server Error" in forgot.get_message()
