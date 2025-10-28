import pytest
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators, LoginPageLocators
from pages.base_page import BasePage
from data import Urls, Credentials


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    browser = request.param
    if browser == "chrome":
        driver = webdriver.Chrome()
    elif browser == "firefox":
        driver = webdriver.Firefox()
    yield driver
    driver.quit()

@pytest.fixture
def unauthenticated_user(driver):
    """Неавторизованный пользователь на главной странице"""
    driver.get(Urls.main_page)
    WebDriverWait(driver, 10).until(EC.invisibility_of_element_located(MainPageLocators.overlay))
    return driver


@pytest.fixture
def authenticated_user(driver):
    """Авторизованный пользователь"""
    driver.get(Urls.main_page)
    WebDriverWait(driver, 10).until(EC.invisibility_of_element_located(MainPageLocators.overlay))

    base_page = BasePage(driver)
    base_page.click_when_ready(MainPageLocators.log_in_to_account_button, MainPageLocators.overlay)

    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LoginPageLocators.email_field))
    driver.find_element(*LoginPageLocators.email_field).send_keys(Credentials.email)
    driver.find_element(*LoginPageLocators.password_field).send_keys(Credentials.password)
    driver.find_element(*LoginPageLocators.entrance_button).click()

    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MainPageLocators.create_burger_title))
    return driver