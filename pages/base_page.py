import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver import ActionChains
from seletools.actions import drag_and_drop
from selenium.common.exceptions import StaleElementReferenceException, NoSuchElementException


class BasePage:
    """Базовый класс со вспомогательными методами"""

    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    # ==================== Навигация ====================

    @allure.step("Открытие страницы: {url}")
    def open_url(self, url: str):
        self.driver.get(url)

    @allure.step("Получение текущего URL")
    def get_current_url(self):
        return self.driver.current_url

    # ==================== Вспомогательные ожидания ====================

    @allure.step("Ожидание видимости элемента")
    def wait_for_visibility(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))

    @allure.step("Ожидание невидимости элемента")
    def wait_for_invisibility(self, locator, timeout=10):
        WebDriverWait(self.driver, timeout).until(EC.invisibility_of_element_located(locator))

    @allure.step("Ожидание кликабельности элемента")
    def wait_for_clickable(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(locator))

    @allure.step("Ожидание части URL: {text}")
    def wait_for_url(self, text, timeout=10):
        WebDriverWait(self.driver, timeout).until(EC.url_contains(text))

    # ==================== Действия ====================

    @allure.step("Клик по элементу")
    def click(self, locator):
        self.driver.find_element(*locator).click()

    @allure.step("Клик по элементу, когда он готов")
    def click_when_ready(self, target_locator, overlay_locator, timeout=15):
        wait = WebDriverWait(self.driver, timeout, ignored_exceptions=(StaleElementReferenceException,))
        el = wait.until(EC.visibility_of_element_located(target_locator))
        ActionChains(self.driver).move_to_element(el).perform()

        def overlay_gone_or_hidden(d):
            try:
                overlay = d.find_element(*overlay_locator)
                return not overlay.is_displayed()
            except NoSuchElementException:
                return True

        wait.until(overlay_gone_or_hidden)
        wait.until(EC.element_to_be_clickable(target_locator))
        ActionChains(self.driver).move_to_element(el).click().perform()

    @allure.step("Ввод текста в поле")
    def input_text(self, locator, text: str):
        field = self.driver.find_element(*locator)
        field.clear()
        field.send_keys(text)

    @allure.step("Перетаскивание элемента")
    def drag_and_drop(self, source_locator, target_locator):
        source = self.driver.find_element(*source_locator)
        target = self.driver.find_element(*target_locator)
        drag_and_drop(self.driver, source, target)

    @allure.step("Получение текста элемента")
    def get_text(self, locator):
        return self.driver.find_element(*locator).text

    @allure.step("Проверка, отображается ли элемент")
    def is_displayed(self, locator):
        try:
            return self.driver.find_element(*locator).is_displayed()
        except Exception:
            return False

    @allure.step("Ожидание увеличения счётчика")
    def wait_for_counter_increase(self, locator, previous_value, timeout=15):
        def counter_increased(driver):
            try:
                current = int(driver.find_element(*locator).text)
                return current > previous_value
            except Exception:
                return False

        WebDriverWait(self.driver, timeout).until(counter_increased)
