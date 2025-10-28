from pages.base_page import BasePage
from locators import OrderFeedPageLocators
import allure


class OrderFeedPage(BasePage):

    @allure.step("Получить значение счётчика")
    def get_counter_value(self, locator):
        text = self.get_text(locator)
        return int(text) if text.isdigit() else 0

    @allure.step("Ожидание счётчика «Выполнено за всё время»")
    def wait_all_time_counter(self):
        self.wait_for_visibility(OrderFeedPageLocators.all_time_counter)

    @allure.step("Ожидание счётчика «Выполнено за сегодня»")
    def wait_today_counter(self):
        self.wait_for_visibility(OrderFeedPageLocators.today_counter)

    @allure.step("Ожидание раздела «В работе»")
    def wait_in_progress_orders_list(self):
        self.wait_for_visibility(OrderFeedPageLocators.in_progress_orders_list)

    @allure.step("Ожидание появления заказа в разделе 'В работе'")
    def wait_for_order_in_progress(self, order_number, timeout=15):
        self.wait.until(
            lambda driver: order_number in self.get_in_progress_orders(),
            f"Заказ {order_number} не появился в разделе 'В работе'"
        )

    @allure.step("Получаем список номеров заказов в разделе 'В работе'")
    def get_in_progress_orders(self):
        orders = self.driver.find_elements(*OrderFeedPageLocators.in_progress_orders_list)
        return [o.text.strip() for o in orders if o.text.strip()]