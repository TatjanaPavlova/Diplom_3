import allure
from pages.main_page import MainPage
from data import Urls
from locators import MainPageLocators


@allure.epic("Stellar Burgers — Основная функциональность")
class TestMainPage:

    @allure.title("Переход по клику на «Конструктор»")
    def test_constructor_button_redirects_to_main(self, driver, start_from_main_page):
        main_page = MainPage(driver)

        # Переходим на ленту заказов, чтобы проверить возврат на главную страницу
        main_page.open_order_feed_page()
        main_page.wait_order_feed_button_in_header()

        # Кликаем по кнопке "Конструктор" и проверяем переход
        main_page.click_constructor_button_in_header()
        main_page.wait_for_url(Urls.main_page)
        assert Urls.main_page in main_page.get_current_url()

    @allure.title("Переход по клику на «Лента заказов»")
    def test_order_feed_button_redirects_to_feed(self, driver, start_from_main_page):
        main_page = MainPage(driver)

        main_page.wait_order_feed_button_in_header()
        main_page.click_order_feed_button_in_header()
        main_page.wait_for_url(Urls.order_feed_page)
        assert Urls.order_feed_page in main_page.get_current_url()

    @allure.title("При клике на ингредиент появляется всплывающее окно с деталями")
    def test_ingredient_details_popup_appears(self, driver, start_from_main_page):
        main_page = MainPage(driver)

        main_page.wait_ingredient()
        main_page.click_ingredient()
        main_page.wait_ingredient_details_window()

        assert main_page.is_displayed(MainPageLocators.ingredient_details_window)

    @allure.title("Всплывающее окно закрывается по клику на крестик")
    def test_close_ingredient_popup(self, driver, start_from_main_page):
        main_page = MainPage(driver)

        main_page.wait_ingredient()
        main_page.click_ingredient()
        main_page.wait_ingredient_details_window()
        main_page.click_close_window_button()
        main_page.wait_for_invisibility(MainPageLocators.ingredient_details_window)

        # Проверяем, что окно больше не отображается
        assert not main_page.is_displayed(MainPageLocators.ingredient_details_window)

    @allure.title("Счётчик ингредиента увеличивается при добавлении в заказ")
    def test_ingredient_counter_increases_when_added(self, driver, start_from_main_page):
        main_page = MainPage(driver)

        main_page.wait_ingredient()
        initial_counter = main_page.get_text(MainPageLocators.ingredient_counter)
        initial_value = int(initial_counter) if initial_counter.isdigit() else 0

        main_page.add_ingredient_to_constructor()
        updated_counter = int(main_page.get_text(MainPageLocators.ingredient_counter))

        assert updated_counter == initial_value + 1