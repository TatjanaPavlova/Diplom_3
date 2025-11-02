import pytest
from selenium import webdriver
from pages.main_page import MainPage
from pages.login_page import LoginPage
from data import Urls, Credentials


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        driver = webdriver.Chrome()
    else:
        driver = webdriver.Firefox()
    yield driver
    driver.quit()


@pytest.fixture
def unauthenticated_user(driver):
    """Неавторизованный пользователь на главной странице"""
    main_page = MainPage(driver)
    main_page.open_url(Urls.main_page)
    main_page.wait_for_invisibility_overlay()
    return driver


@pytest.fixture
def authenticated_user(driver):
    """Авторизованный пользователь"""
    login_page = LoginPage(driver)
    login_page.open_url(Urls.login_page)
    
    # Логинимся
    login_page.login(Credentials.email, Credentials.password)
    
    # Создаём объект MainPage, чтобы работать с главной страницей после логина
    main_page = MainPage(driver)
    main_page.wait_for_invisibility_overlay()
    main_page.wait_page_ready()
    
    return driver