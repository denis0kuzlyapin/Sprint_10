from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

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
        #Получить список классов кнопки (для проверки активности)
        button = self.wait.until(EC.presence_of_element_located(locator))
        classes = button.get_attribute("class").split()
        return classes

    def drag_and_drop_js(self, source_locator, target_locator):
        # Перетащить элемент через JavaScript
        source = self.find_element(source_locator)
        target = self.find_element(target_locator)
        script = """
            function simulateDragDrop(source, target) {
                var dragStartEvent = new MouseEvent('dragstart', {
                    view: window,
                    bubbles: true,
                    cancelable: true,
                    clientX: source.getBoundingClientRect().left,
                    clientY: source.getBoundingClientRect().top
                });
                var dropEvent = new MouseEvent('drop', {
                    view: window,
                    bubbles: true,
                    cancelable: true,
                    clientX: target.getBoundingClientRect().left,
                    clientY: target.getBoundingClientRect().top
                });
                var dragEndEvent = new MouseEvent('dragend', {
                    view: window,
                    bubbles: true,
                    cancelable: true,
                    clientX: target.getBoundingClientRect().left,
                    clientY: target.getBoundingClientRect().top
                });
                source.dispatchEvent(dragStartEvent);
                target.dispatchEvent(dropEvent);
                source.dispatchEvent(dragEndEvent);
            }
            simulateDragDrop(arguments[0], arguments[1]);
        """
        self.driver.execute_script(script, source, target)

    def scroll_to_element_in_container(self, container_locator, element_locator):
        # Прокрутить внутренний контейнер
        container = self.find_element(container_locator)
        element = self.find_element(element_locator)
        self.driver.execute_script(
            """
            arguments[0].scrollTop = arguments[1].offsetTop - arguments[0].offsetHeight/2;
        """,
            container,
            element,
        )

    def wait_until_true(self, condition, timeout=10):
        # Ждать, пока переданное условие не вернёт True
        try:
            WebDriverWait(self.driver, timeout).until(lambda d: condition())
            return True
        except TimeoutException:
            return False
