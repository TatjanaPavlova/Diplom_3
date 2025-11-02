from selenium.webdriver.common.by import By


class MainPageLocators:

    # кнопка "Конструктор" в шапке
    constructor_button = (By.XPATH, "//a[p[text()='Конструктор']]")

    # кнопка "Лента Заказов" в шапке
    order_feed_button = (By.XPATH, "//a[p[text()='Лента Заказов']]")

    # первый ингредиент на странице
    ingredient = (By.XPATH, "(//a[contains(@class, 'BurgerIngredient_ingredient')])[1]")

    # счётчик первого ингредиента
    ingredient_counter = (By.XPATH, "(//p[contains(@class, 'counter_counter__num')])[1]")

    # всплывающее окно "Детали ингредиента"
    ingredient_details_window = (By.XPATH, "//div[contains(@class, 'Modal_modal__container')]")

    # крестик, закрывающий окно деталей ингредиента
    close_window_button = (By.XPATH, "//h2[contains(@class,'text_type_main-large')]/parent::div/parent::div/button[contains(@class, 'close')]")

    # зона конструктора, куда перетаскиваются ингредиенты
    constructor_drop_zone = (By.XPATH, "//div[contains(@class, 'constructor-element')]")

    # кнопка "Войти в аккаунт"
    log_in_to_account_button = (By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]")

    # кнопка "Оформить заказ"
    place_order_button = (By.XPATH, "//button[contains(@class, 'button_button') and text()='Оформить заказ']")

    # всплывающее окно с номером заказа
    order_details_window = (By.XPATH, "//div[contains(@class, 'Modal_modal__container')]")

    # номер заказа
    order_number = (By.CSS_SELECTOR, "h2.Modal_modal__title_shadow__3ikwq")

    # крестик, закрывающий окно оформления заказа
    order_modal_close_button = (By.XPATH, "//h2[contains(@class,'text_type_digits-large')]/parent::div/parent::div/button[contains(@class, 'close')]")

    # заголовок на главной странице
    create_burger_title = (By.XPATH, "//h1[contains(text(), 'Соберите бургер')]")

    # overlay (затемнение)
    overlay = (By.XPATH, "//div[contains(@class, 'Modal_modal_overlay__')]")


class OrderFeedPageLocators:

    # счётчик "Выполнено за всё время"
    all_time_counter = (By.XPATH, "//p[preceding-sibling::p[text()='Выполнено за все время:']]")

    # счётчик "Выполнено за сегодня"
    today_counter = (By.XPATH, "//p[preceding-sibling::p[text()='Выполнено за сегодня:']]")

    # раздел "В работе"
    in_progress_orders_list = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady')]")


class LoginPageLocators:

    email_field = (By.XPATH, "//label[contains(text(), 'Email')]/following-sibling::input")
    password_field = (By.XPATH, "//label[contains(text(), 'Пароль')]/following-sibling::input")
    entrance_button = (By.XPATH, "//button[text()='Войти']")
