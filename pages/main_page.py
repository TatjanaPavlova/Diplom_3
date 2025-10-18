from pages.base_page import BasePage
from locators import MainPageLocators
import allure


class MainPage(BasePage):

    @allure.step('Ожидание кнопки "Конструктор" в хэдере')
    def wait_constructor_button_in_header(self):
        self.wait_for_visibility(MainPageLocators.constructor_button)

    @allure.step('Клик по кнопке "Конструктор" в хэдере')
    def click_constructor_button_in_header(self):
        self.click(MainPageLocators.constructor_button)

    @allure.step('Ожидание кнопки "Лента Заказов" в хэдере')
    def wait_order_feed_button_in_header(self):
        self.wait_for_visibility(MainPageLocators.order_feed_button)

    @allure.step('Клик по кнопке "Лента Заказов" в хэдере')
    def click_constructor_button_in_header(self):
        self.click(MainPageLocators.order_feed_button)
    
    @allure.step('Ожидание ингредиента')
    def wait_ingredient(self):
        self.wait_for_visibility(MainPageLocators.ingredient)

    @allure.step('Клик по ингредиенту')
    def click_ingredient(self):
        self.click(MainPageLocators.ingredient)

    @allure.step('Ожидание окна с деталями ингредиента')
    def wait_ingredient_details_window(self):
        self.wait_for_visibility(MainPageLocators.ingredient_details_window)

    @allure.step('Клик на крестик, закрывающий окно')
    def click_close_window_button(self):
        self.click(MainPageLocators.close_window_button)

    @allure.step('Добавление ингредиента в конструктор')
    def add_ingredient_to_constructor(self):
        self.drag_and_drop(
            MainPageLocators.ingredient,
            MainPageLocators.constructor_drop_zone
        )

    @allure.step('Клик на кнопку "Оформить заказ"')
    def click_close_window_button(self):
        self.click(MainPageLocators.close_window_button)

    @allure.step('Ожидание невидимости затемняющего фона')
    def wait_for_invisibility_overlay(self):
        self.wait_for_invisibility(MainPageLocators.overlay)