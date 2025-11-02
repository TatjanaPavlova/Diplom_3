import allure
from pages.base_page import BasePage
from locators import OrderFeedPageLocators
from data import Urls


class OrderFeedPage(BasePage):
    """Страница Ленты заказов"""

    @allure.step("Открытие страницы 'Лента заказов'")
    def open_order_feed_page(self):
        """Открывает страницу ленты заказов"""
        self.open_url(Urls.order_feed_page)
    
    @allure.step("Получить значение счётчика 'Выполнено за всё время'")
    def get_all_time_counter_value(self):
        raw = self.get_text(OrderFeedPageLocators.all_time_counter)
        return int(raw) if raw and raw.isdigit() else 0

    @allure.step("Получить значение счётчика 'Выполнено за сегодня'")
    def get_today_counter_value(self):
        raw = self.get_text(OrderFeedPageLocators.today_counter)
        return int(raw) if raw and raw.isdigit() else 0

    @allure.step("Ожидание появления счётчика 'Выполнено за всё время'")
    def wait_all_time_counter(self):
        self.wait_for_visibility(OrderFeedPageLocators.all_time_counter)

    @allure.step("Ожидание появления счётчика 'Выполнено за сегодня'")
    def wait_today_counter(self):
        self.wait_for_visibility(OrderFeedPageLocators.today_counter)

    @allure.step("Ждём увеличения счётчика 'Выполнено за всё время'")
    def wait_for_all_time_counter_increase(self, previous_value):
        self.wait_for_counter_increase(OrderFeedPageLocators.all_time_counter, previous_value)

    @allure.step("Ждём увеличения счётчика 'Выполнено за сегодня'")
    def wait_for_today_counter_increase(self, previous_value):
        self.wait_for_counter_increase(OrderFeedPageLocators.today_counter, previous_value)

    @allure.step("Ожидание раздела 'В работе'")
    def wait_in_progress_orders_list(self):
        self.wait_for_visibility(OrderFeedPageLocators.in_progress_orders_list)

    @allure.step("Получение списка номеров заказов в разделе 'В работе'")
    def get_in_progress_orders(self):
        orders = self.driver.find_elements(*OrderFeedPageLocators.in_progress_orders_list)
        return [o.text.strip() for o in orders if o.text.strip()]

    @allure.step("Ожидание появления заказа в разделе 'В работе'")
    def wait_for_order_in_progress(self, order_number, timeout=15):
        self.wait.until(
            lambda driver: order_number in self.get_in_progress_orders(),
            f"Заказ {order_number} не появился в разделе 'В работе'"
        )