import pytest
from pages.login_page import LoginPage
from utils.config import BASE_URL
from utils.test_data import valid_user, invalid_users

def test_login_with_valid_credentials(driver):
    login = LoginPage(driver)
    login.load(BASE_URL)
    login.login(valid_user["username"], valid_user["password"])

    assert "You logged into a secure area!" in login.get_message()

@pytest.mark.parametrize("data", invalid_users)
def test_login_with_invalid_credentials(driver, data):
    login = LoginPage(driver)
    login.load(BASE_URL)
    login.login(data["username"], data["password"])

    assert "invalid" in login.get_message().lower()
