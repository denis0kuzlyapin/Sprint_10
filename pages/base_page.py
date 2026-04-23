from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.action_chains import ActionChains

from locators.base_page_locators import BaseLocators
from constants import Url


class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.base_locators = BaseLocators()

    def open_page(self, test_page):
        self.driver.get(test_page)

    def open_base_page(self):
        self.open_page(Url.BASE_URL)

    def send_keys(self, locator, value):
        # Ввести текст в поле ввода
        self.wait.until(EC.visibility_of_element_located(locator)).send_keys(value)

    def click(self, locator):
        # Кликнуть на элемент с ожиданием его кликабельности
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def click_slaider(self):
        self.wait.until(EC.element_to_be_clickable(self.base_locators.SLAIDER)).click()

    def wait_visible(self, locator, timeout=10):
        # Ожидать видимость элемента
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_clickable(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator))

    def is_element_visible(self, locator, timeout=5):
        # Проверить, видим ли элемент на странице
        try:
            self.wait_visible(locator, timeout)
            return True
        except TimeoutException:
            return False

    def get_text(self, locator):
        # Получить текст элемента по локатору
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text

    def get_button_state(self, locator):
        # Получить список классов кнопки (для проверки активности)
        button = self.wait.until(EC.presence_of_element_located(locator))
        classes = button.get_attribute("class").split()
        return classes

    def hover(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        action = ActionChains(self.driver)
        action.move_to_element(element).perform()

    # Дождаться исчезновения окна с поиском машины
    def wait_for_window_to_disappear(self, locator, timeout=30):
        WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    def wait_until_true(self, condition, timeout=10):
        # Ждать, пока переданное условие не вернёт True
        try:
            WebDriverWait(self.driver, timeout).until(lambda d: condition())
            return True
        except TimeoutException:
            return False
