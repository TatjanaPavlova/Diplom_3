import allure
from pages.base_page import BasePage
from locators import LoginPageLocators, MainPageLocators


class LoginPage(BasePage):
    """Страница авторизации"""

    @allure.step("Авторизация пользователя")
    def login(self, email, password):
        self.input_text(LoginPageLocators.email_field, email)
        self.input_text(LoginPageLocators.password_field, password)
        self.click(LoginPageLocators.entrance_button)
        # ждём, пока главная страница загрузится
        self.wait_for_visibility(MainPageLocators.create_burger_title)