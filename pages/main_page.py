import allure
from pages.base_page import BasePage
from locators import MainPageLocators
from data import Urls


class MainPage(BasePage):
    """Главная страница Stellar Burgers"""

    @allure.step("Открытие главной страницы")
    def open_main_page(self):
        """Открывает страницу ленты заказов"""
        self.open_url(Urls.main_page)

    @allure.step("Клик по кнопке 'Конструктор' в хэдере")
    def click_constructor_button_in_header(self):
        self.click_when_ready(MainPageLocators.constructor_button, MainPageLocators.overlay)

    @allure.step("Клик по кнопке 'Лента Заказов' в хэдере")
    def click_order_feed_button_in_header(self):
        self.click_when_ready(MainPageLocators.order_feed_button, MainPageLocators.overlay)

    @allure.step("Ожидание ингредиента на странице")
    def wait_ingredient(self):
        self.wait_for_visibility(MainPageLocators.ingredient)

    @allure.step("Клик по ингредиенту")
    def click_ingredient(self):
        self.click_when_ready(MainPageLocators.ingredient, MainPageLocators.overlay)

    @allure.step("Ожидание окна с деталями ингредиента")
    def wait_ingredient_details_window(self):
        self.wait_for_visibility(MainPageLocators.ingredient_details_window)

    @allure.step("Закрытие окна деталей ингредиента")
    def close_ingredient_details_modal(self):
        self.click(MainPageLocators.close_window_button)
        self.wait_for_invisibility(MainPageLocators.ingredient_details_window)

    @allure.step("Добавление ингредиента в конструктор")
    def add_ingredient_to_constructor(self):
        self.wait_for_invisibility(MainPageLocators.overlay)
        self.drag_and_drop(MainPageLocators.ingredient, MainPageLocators.constructor_drop_zone)

    @allure.step("Получение текущего значения счётчика ингредиента")
    def get_ingredient_counter_value(self):
        raw = self.get_text(MainPageLocators.ingredient_counter)
        return int(raw) if raw and raw.isdigit() else 0

    @allure.step("Клик по кнопке 'Оформить заказ'")
    def click_place_order_button(self):
        self.wait_for_invisibility(MainPageLocators.overlay)
        self.click_when_ready(MainPageLocators.place_order_button, MainPageLocators.overlay)

    @allure.step("Закрытие модального окна заказа")
    def click_close_modal_order(self):
        self.click(MainPageLocators.order_modal_close_button)

    @allure.step("Ожидание обновления номера заказа")
    def wait_for_order_number_update(self):
        initial_number = self.driver.find_element(*MainPageLocators.order_number).text.strip()
        self.wait.until(
            lambda driver: driver.find_element(*MainPageLocators.order_number).text.strip() != initial_number
        )
        return self.driver.find_element(*MainPageLocators.order_number).text.strip()

    @allure.step("Проверка, что окно деталей ингредиента отображается")
    def ingredient_details_window_is_displayed(self):
        return self.is_displayed(MainPageLocators.ingredient_details_window)

    @allure.step("Ожидание исчезновения overlay")
    def wait_for_invisibility_overlay(self):
        self.wait_for_invisibility(MainPageLocators.overlay)

    @allure.step("Ожидание загрузки главной страницы")
    def wait_page_ready(self):
        self.wait_for_visibility(MainPageLocators.create_burger_title)

    @allure.step("Ожидание увеличения счётчика ингредиента")
    def wait_for_ingredient_counter_increase(self, previous_value):
        self.wait_for_counter_increase(MainPageLocators.ingredient_counter, previous_value)

    @allure.step("Проверка, что окно деталей ингредиента отображается")
    def ingredient_details_window_is_displayed(self):
        return self.is_displayed(MainPageLocators.ingredient_details_window)

    @allure.step("Ожидание исчезновения окна деталей ингредиента")
    def wait_ingredient_details_window_invisible(self):
        self.wait_for_invisibility(MainPageLocators.ingredient_details_window)