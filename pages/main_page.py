from pages.base_page import BasePage
from locators import MainPageLocators
import allure


class MainPage(BasePage):

    @allure.step("Ожидание исчезновения overlay")
    def wait_for_invisibility_overlay(self, timeout=10):
        self.wait_for_invisibility(MainPageLocators.overlay, timeout)

    @allure.step("Ожидание кнопки 'Конструктор' в хэдере")
    def wait_constructor_button_in_header(self):
        self.wait_for_visibility(MainPageLocators.constructor_button)

    @allure.step("Клик по кнопке 'Конструктор' в хэдере")
    def click_constructor_button_in_header(self):
        self.click_when_ready(MainPageLocators.constructor_button, MainPageLocators.overlay)

    @allure.step("Ожидание кнопки 'Лента Заказов' в хэдере")
    def wait_order_feed_button_in_header(self):
        self.wait_for_visibility(MainPageLocators.order_feed_button)

    @allure.step("Клик по кнопке 'Лента Заказов' в хэдере")
    def click_order_feed_button_in_header(self):
        self.click_when_ready(MainPageLocators.order_feed_button, MainPageLocators.overlay)

    @allure.step("Ожидание ингредиента на странице")
    def wait_ingredient(self, timeout=10):
        """Ожидаем появления первого ингредиента на странице"""
        return self.wait_for_visibility(MainPageLocators.ingredient, timeout)

    @allure.step("Клик по ингредиенту")
    def click_ingredient(self):
        self.click_when_ready(MainPageLocators.ingredient, MainPageLocators.overlay)

    @allure.step("Ожидание окна с деталями ингредиента")
    def wait_ingredient_details_window(self, timeout=10):
        return self.wait_for_visibility(MainPageLocators.ingredient_details_window, timeout)

    @allure.step('Закрытие модального окна деталей ингредиента')
    def close_ingredient_details_modal(self):
        self.click(MainPageLocators.close_window_button)
        self.wait_for_invisibility(MainPageLocators.ingredient_details_window)

    @allure.step("Добавление ингредиента в конструктор")
    def add_ingredient_to_constructor(self):
        self.wait_for_invisibility_overlay()
        self.drag_and_drop(MainPageLocators.ingredient, MainPageLocators.constructor_drop_zone)

    @allure.step("Клик по кнопке 'Оформить заказ'")
    def click_place_order_button(self):
        self.wait_for_invisibility_overlay()
        self.click_when_ready(MainPageLocators.place_order_button, MainPageLocators.overlay)

    @allure.step("Закрытие модального окна заказа")
    def click_close_modal_order(self):
        self.click(MainPageLocators.order_modal_close_button)

    @allure.step("Ожидание обновления номера заказа в модалке")
    def wait_for_order_number_update(self, timeout=15):
        """Ждём, пока номер заказа в модалке изменится (обновится после загрузки)"""
        # Сохраняем первоначальное значение
        initial_number = self.driver.find_element(*MainPageLocators.order_number).text.strip()

        # Ждём, пока текст в этом элементе станет другим
        self.wait.until(
            lambda driver: driver.find_element(*MainPageLocators.order_number).text.strip() != initial_number
        )

        # Возвращаем обновлённое значение
        return self.driver.find_element(*MainPageLocators.order_number).text.strip()