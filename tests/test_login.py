from pages.login_page import LoginPage
import pytest

@pytest.mark.smoke
def test_valid_login(driver):
    login_page = LoginPage(driver)

    login_page.open()
    inventory_page = login_page.login("standard_user", "secret_sauce")

    assert inventory_page.is_loaded()


@pytest.mark.regression
@pytest.mark.parametrize(
    "username,password,expected_error",
    [
        ("wrong_user", "secret_sauce", "Username and password do not match"),
        ("", "secret_sauce", "Username is required"),
        ("standard_user", "", "Password is required"),
    ],
)
def test_invalid_login(driver, username, password, expected_error):
    login_page = LoginPage(driver)
    login_page.open()

    login_page.login(username, password)

    error_message = login_page.get_error_message()

    assert expected_error in error_message

