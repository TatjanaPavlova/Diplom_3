from selenium.webdriver.common.by import By


class MainPageLocators:

    # кнопка "Конструктор" в шапке
    constructor_button = (By.XPATH, "//a[p[(text())='Конструктор']]")
    
    # кнопка "Лента заказов" в шапке
    order_feed_button = (By.XPATH, "//a[p[(text())='Лента Заказов']]")

    # первый ингредиент на странице
    ingredient = (By.XPATH, "(//a[contains(@class, 'BurgerIngredient_ingredient')])[1]")

    # счётчик первого ингредиента
    ingredient_counter = (By.XPATH, "(//p[contains(@class, 'counter_counter__num')])[1]")

    # всплывающее окно "Детали ингредиента"
    ingredient_details_window = (By.XPATH, "//div[contains(@class, 'Modal_modal__container')]")

    # крестик, закрывающий окно
    close_window_button = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")

    # сюда перетягивать ингредиенты
    constructor_drop_zone = (By.XPATH, "//div[contains(@class, 'constructor-element')]")

    # кнопка "Войти в аккаунт"
    log_in_to_account_button = (By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]")

    # кнопка "Оформить заказ"
    place_order_button = (By.XPATH, "//button[contains(@class, 'button_button') and text()='Оформить заказ']")

    # надпись "Соберите бургер" на главной странице
    create_burger_title = (By.XPATH, "//h1[contains(text(), 'Соберите бургер')]")

    # затемняющий фон (оверлей)
    overlay = (By.XPATH, "//div[contains(@class, 'Modal_modal_overlay')]")


class OrderFeedPageLocators:

    # счётчик "Выполнено за всё время"
    all_time_counter = (By.XPATH, "//p[contains(@class, 'OrderFeed_number__2MbrQ') and preceding-sibling::p[text()='Выполнено за все время:']]")

    # счётчик "Выполнено за сегодня"
    today_counter = (By.XPATH, "//p[contains(@class, 'OrderFeed_number__2MbrQ') and preceding-sibling::p[text()='Выполнено за сегодня:']]")

    # раздел "В работе"
    in_progress_orders_list = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady')]")


class LoginPageLocators:

    # поле "Email"
    email_field = (By.XPATH, "//div[label[contains(text(), 'Email')]]//input")

    # поле "Пароль"
    password_field = (By.XPATH, "//div[label[contains(text(), 'Пароль')]]//input")

    # надпись "Вход"
    #entrance_label = (By.XPATH, "//h2[text()='Вход']")

    # кнопка "Войти" на странице авторизации
    entrance_button = (By.XPATH, "//button[text()='Войти']")

    