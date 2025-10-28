from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver import ActionChains
from seletools.actions import drag_and_drop
from selenium.common.exceptions import StaleElementReferenceException, NoSuchElementException
from data import Urls
import allure


# предикат для проверки отсутствия видимых overlay
def no_visible_overlays(driver, overlay_locator):
    elems = driver.find_elements(*overlay_locator)
    return not elems or all(not e.is_displayed() for e in elems)


class BasePage:

    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    # ==================== Навигация ====================

    @allure.step("Открытие главной страницы")
    def open_main_page(self):
        self.driver.get(Urls.main_page)

    @allure.step("Открытие ленты заказов")
    def open_order_feed_page(self):
        self.driver.get(Urls.order_feed_page)

    @allure.step("Получение текущего URL")
    def get_current_url(self):
        return self.driver.current_url

    # ==================== Вспомогательные ожидания ====================

    def wait_for_visibility(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))

    def wait_for_invisibility(self, locator, timeout=10):
        WebDriverWait(self.driver, timeout).until(EC.invisibility_of_element_located(locator))

    def wait_for_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(locator))

    def wait_for_url(self, text, timeout=10):
        WebDriverWait(self.driver, timeout).until(EC.url_contains(text))

    # ==================== Действия с элементами ====================

    def click_when_ready(self, target_locator, overlay_locator, timeout=15):
        """Клик, когда элемент видим, кликабелен и overlay исчез или невидим"""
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

    def click(self, locator):
        self.driver.find_element(*locator).click()

    def get_text(self, locator):
        return self.driver.find_element(*locator).text

    def is_displayed(self, locator):
        try:
            return self.driver.find_element(*locator).is_displayed()
        except Exception:
            return False

    def drag_and_drop(self, source_locator, target_locator):
        source = self.driver.find_element(*source_locator)
        target = self.driver.find_element(*target_locator)
        drag_and_drop(self.driver, source, target)

    # ==================== Проверки и ожидания ====================

    def wait_for_counter_increase(self, locator, previous_value, timeout=15):
        """Ждёт, пока числовое значение увеличится"""
        def counter_increased(driver):
            try:
                current = int(driver.find_element(*locator).text)
                return current > previous_value
            except Exception:
                return False

        WebDriverWait(self.driver, timeout).until(counter_increased)
