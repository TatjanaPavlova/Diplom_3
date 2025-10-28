import allure
from pages.main_page import MainPage
from data import Urls
from locators import MainPageLocators


@allure.epic("Stellar Burgers — Основная функциональность")
class TestMainPage:

    @allure.title("Переход по клику на «Конструктор»")
    def test_constructor_button_redirects_to_main(self, unauthenticated_user):
        page = MainPage(unauthenticated_user)

        # сначала откроем страницу "Лента заказов", чтобы затем проверить возврат в "Конструктор"
        page.open_order_feed_page()
        page.wait_for_invisibility_overlay()
        page.wait_for_url(Urls.order_feed_page)

        page.click_constructor_button_in_header()
        page.wait_for_url(Urls.main_page)
        assert Urls.main_page in page.get_current_url()

    @allure.title("Переход по клику на раздел «Лента Заказов»")
    def test_order_feed_button_redirects_to_feed(self, unauthenticated_user):
        page = MainPage(unauthenticated_user)

        page.wait_for_invisibility_overlay()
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
        assert page.is_displayed(MainPageLocators.ingredient_details_window)

    @allure.title("Всплывающее окно закрывается кликом по крестику")
    def test_close_ingredient_popup(self, unauthenticated_user):
        page = MainPage(unauthenticated_user)

        page.wait_for_invisibility_overlay()
        page.wait_ingredient()
        page.click_ingredient()
        page.wait_ingredient_details_window()
        page.close_ingredient_details_modal()

        # дождались невидимости окна с деталями
        page.wait_for_invisibility(MainPageLocators.ingredient_details_window)
        assert not page.is_displayed(MainPageLocators.ingredient_details_window)

    @allure.title("Счётчик ингредиента увеличивается при добавлении в заказ")
    def test_ingredient_counter_increases_when_added(self, unauthenticated_user):
        page = MainPage(unauthenticated_user)

        page.wait_for_invisibility_overlay()
        page.wait_ingredient()

        # читаем текущее значение (если пусто — считаем 0)
        raw = page.get_text(MainPageLocators.ingredient_counter)
        initial_value = int(raw) if raw and raw.isdigit() else 0

        page.add_ingredient_to_constructor()

        # после перетаскивания ждём изменения счётчика
        page.wait_for_counter_increase(MainPageLocators.ingredient_counter, initial_value)
        updated_raw = page.get_text(MainPageLocators.ingredient_counter)
        updated_value = int(updated_raw) if updated_raw and updated_raw.isdigit() else 0

        assert updated_value > initial_value