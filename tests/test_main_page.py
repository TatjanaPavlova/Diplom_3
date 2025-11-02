import allure
from pages.main_page import MainPage
from data import Urls


@allure.epic("Stellar Burgers — Основная функциональность")
class TestMainPage:

    @allure.title("Переход по клику на «Конструктор»")
    def test_constructor_button_redirects_to_main(self, unauthenticated_user):
        page = MainPage(unauthenticated_user)

        page.click_constructor_button_in_header()
        page.wait_for_url(Urls.main_page)
        assert Urls.main_page in page.get_current_url()

    @allure.title("Переход по клику на раздел «Лента Заказов»")
    def test_order_feed_button_redirects_to_feed(self, unauthenticated_user):
        page = MainPage(unauthenticated_user)

        page.click_order_feed_button_in_header()
        page.wait_for_url(Urls.order_feed_page)
        assert Urls.order_feed_page in page.get_current_url()

    @allure.title("При клике на ингредиент появляется всплывающее окно с деталями")
    def test_ingredient_details_popup_appears(self, unauthenticated_user):
        page = MainPage(unauthenticated_user)

        page.wait_for_invisibility_overlay()
        page.wait_ingredient()
        page.click_ingredient()
        page.wait_ingredient_details_window()
        assert page.ingredient_details_window_is_displayed()

    @allure.title("Всплывающее окно закрывается кликом по крестику")
    def test_close_ingredient_popup(self, unauthenticated_user):
        page = MainPage(unauthenticated_user)

        page.wait_for_invisibility_overlay()
        page.wait_ingredient()
        page.click_ingredient()
        page.wait_ingredient_details_window()
        page.close_ingredient_details_modal()

        page.wait_ingredient_details_window_invisible()
        assert not page.ingredient_details_window_is_displayed()

    @allure.title("Счётчик ингредиента увеличивается при добавлении в заказ")
    def test_ingredient_counter_increases_when_added(self, unauthenticated_user):
        page = MainPage(unauthenticated_user)

        page.wait_for_invisibility_overlay()
        page.wait_ingredient()
        initial_value = page.get_ingredient_counter_value()

        page.add_ingredient_to_constructor()
        page.wait_for_ingredient_counter_increase(initial_value)
        updated_value = page.get_ingredient_counter_value()

        assert updated_value > initial_value