import allure
from pages.main_page import MainPage
from pages.order_feed import OrderFeedPage
from locators import OrderFeedPageLocators


@allure.feature("Раздел «Лента заказов»")
class TestOrderFeed:

    @allure.title("Счётчик «Выполнено за всё время» увеличивается после создания заказа")
    def test_all_time_counter_increases_after_order(self, authenticated_user):
        main_page = MainPage(authenticated_user)
        order_feed = OrderFeedPage(authenticated_user)

        # получаем текущее значение счётчика "Выполнено за все время"
        order_feed.open_order_feed_page()
        order_feed.wait_all_time_counter()
        old_value_raw = order_feed.get_text(OrderFeedPageLocators.all_time_counter)
        old_value = int(old_value_raw) if old_value_raw and old_value_raw.isdigit() else 0

        # создаём заказ
        main_page.open_main_page()
        main_page.wait_for_invisibility_overlay()
        main_page.wait_ingredient()
        main_page.add_ingredient_to_constructor()
        main_page.click_place_order_button()
        main_page.wait_for_order_number_update()
        main_page.click_close_modal_order()

        # ждём увеличения счётчика
        order_feed.open_order_feed_page()
        order_feed.wait_for_counter_increase(OrderFeedPageLocators.all_time_counter, old_value)
        new_value_raw = order_feed.get_text(OrderFeedPageLocators.all_time_counter)
        new_value = int(new_value_raw) if new_value_raw and new_value_raw.isdigit() else 0

        assert new_value > old_value, "Счётчик 'Выполнено за всё время' не увеличился после создания заказа"

    @allure.title("Счётчик «Выполнено за сегодня» увеличивается после создания заказа")
    def test_today_counter_increases_after_order(self, authenticated_user):
        main_page = MainPage(authenticated_user)
        order_feed = OrderFeedPage(authenticated_user)

        # получаем текущее значение счётчика "Выполнено за сегодня"
        order_feed.open_order_feed_page()
        order_feed.wait_today_counter()
        old_value_raw = order_feed.get_text(OrderFeedPageLocators.today_counter)
        old_value = int(old_value_raw) if old_value_raw and old_value_raw.isdigit() else 0

        # создаём заказ
        main_page.open_main_page()
        main_page.wait_for_invisibility_overlay()
        main_page.wait_ingredient()
        main_page.add_ingredient_to_constructor()
        main_page.click_place_order_button()
        main_page.wait_for_order_number_update()
        main_page.click_close_modal_order()

        # ждём увеличения счётчика
        order_feed.open_order_feed_page()
        order_feed.wait_for_counter_increase(OrderFeedPageLocators.today_counter, old_value)
        new_value_raw = order_feed.get_text(OrderFeedPageLocators.today_counter)
        new_value = int(new_value_raw) if new_value_raw and new_value_raw.isdigit() else 0

        assert new_value > old_value, "Счётчик 'Выполнено за сегодня' не увеличился после создания заказа"

    @allure.title("После оформления заказа его номер появляется в разделе «В работе»")
    def test_order_appears_in_progress(self, authenticated_user):
        main_page = MainPage(authenticated_user)
        order_feed = OrderFeedPage(authenticated_user)

        # создаём заказ
        main_page.open_main_page()
        main_page.wait_for_invisibility_overlay()
        main_page.wait_ingredient()
        main_page.add_ingredient_to_constructor()
        main_page.click_place_order_button()

        # Ждём появления номера заказа
        order_number = main_page.wait_for_order_number_update()

        main_page.click_close_modal_order()

        order_feed.open_order_feed_page()
        order_feed.wait_for_order_in_progress(order_number)
        order_feed.wait_in_progress_orders_list()

        # Получаем все номера заказов из списка "В работе"
        in_progress_numbers = order_feed.get_in_progress_orders()

        assert order_number in in_progress_numbers, f"Номер заказа {order_number} не появился в разделе 'В работе'"