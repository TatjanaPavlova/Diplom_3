from pages.base_page import BasePage
from locators import OrderFeedPageLocators
import allure


class OrderFeedPage(BasePage):

    @allure.step('Ожидание счётчика "Выполнено за всё время"')
    def wait_all_time_counter(self):
        self.wait_for_visibility(OrderFeedPageLocators.all_time_counter)

    @allure.step('Ожидание счётчика "Выполнено за сегодня"')
    def wait_today_counter(self):
        self.wait_for_visibility(OrderFeedPageLocators.today_counter)

    @allure.step('Ожидание раздела "В работе"')
    def wait_in_progress_orders_list(self):
        self.wait_for_visibility(OrderFeedPageLocators.in_progress_orders_list)