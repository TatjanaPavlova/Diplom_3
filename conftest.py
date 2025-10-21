import pytest
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators, LoginPageLocators
from data import *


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
def wait(driver):
    """Фикстура для явных ожиданий"""
    return WebDriverWait(driver, 10)


@pytest.fixture 
def start_from_main_page(driver):  # Вход с главной страницы
    driver.get(Urls.main_page)

    driver.find_element(*MainPageLocators.log_in_to_account_button).click()  # Нажать на кнопку "Войти в аккаунт"   
    driver.find_element(*LoginPageLocators.email_field).send_keys(Credentials.email)   # Ввести email
    driver.find_element(*LoginPageLocators.password_field).send_keys(Credentials.password)  # Ввести пароль
    driver.find_element(*LoginPageLocators.entrance_button).click()  # Нажать на кнопку "Войти"

    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MainPageLocators.create_burger_title))

    return driver