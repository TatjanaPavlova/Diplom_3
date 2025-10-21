import allure
from pages.main_page import MainPage
from pages.order_feed import OrderFeedPage
from locators import MainPageLocators, OrderFeedPageLocators


@allure.feature("Раздел «Лента заказов»")
class TestOrderFeed:

    @allure.title("Счётчик «Выполнено за всё время» увеличивается после создания заказа")
    def test_all_time_counter_increases_after_order(self, driver, start_from_main_page):
        main_page = MainPage(driver)
        order_feed = OrderFeedPage(driver)

        # Получаем текущее значение счётчика
        order_feed.open_order_feed_page()
        order_feed.wait_all_time_counter()
        old_value = int(order_feed.get_text(OrderFeedPageLocators.all_time_counter))

        # Создаём новый заказ на главной странице
        main_page.open_main_page()
        main_page.wait_ingredient()
        main_page.add_ingredient_to_constructor()
        main_page.click_place_order_button()
        main_page.wait_for_invisibility(MainPageLocators.overlay)

        # Проверяем обновлённый счётчик
        order_feed.open_order_feed_page()
        order_feed.wait_all_time_counter()
        new_value = int(order_feed.get_text(OrderFeedPageLocators.all_time_counter))

        assert new_value > old_value, "Счётчик 'Выполнено за всё время' не увеличился после создания заказа"

    @allure.title("Счётчик «Выполнено за сегодня» увеличивается после создания заказа")
    def test_today_counter_increases_after_order(self, driver, start_from_main_page):
        main_page = MainPage(driver)
        order_feed = OrderFeedPage(driver)

        # Текущее значение счётчика
        order_feed.open_order_feed_page()
        order_feed.wait_today_counter()
        old_value = int(order_feed.get_text(OrderFeedPageLocators.today_counter))

        # Создаём заказ
        main_page.open_main_page()
        main_page.wait_ingredient()
        main_page.add_ingredient_to_constructor()
        main_page.click_place_order_button()
        main_page.wait_for_invisibility(MainPageLocators.overlay)

        # Проверяем обновление счётчика
        order_feed.open_order_feed_page()
        order_feed.wait_today_counter()
        new_value = int(order_feed.get_text(OrderFeedPageLocators.today_counter))

        assert new_value > old_value, "Счётчик 'Выполнено за сегодня' не увеличился после создания заказа"

    @allure.title("После оформления заказа его номер появляется в разделе «В работе»")
    def test_order_appears_in_in_progress(self, driver, start_from_main_page):
        main_page = MainPage(driver)
        order_feed = OrderFeedPage(driver)

        # Создаём заказ на главной странице
        main_page.open_main_page()
        main_page.wait_ingredient()
        main_page.add_ingredient_to_constructor()
        main_page.click_place_order_button()
        main_page.wait_for_invisibility(MainPageLocators.overlay)

        # Проверяем, что новый заказ отображается в разделе "В работе"
        order_feed.open_order_feed_page()
        order_feed.wait_in_progress_orders_list()

        assert order_feed.is_displayed(OrderFeedPageLocators.in_progress_orders_list), \
            "Новый заказ не отображается в разделе 'В работе'"