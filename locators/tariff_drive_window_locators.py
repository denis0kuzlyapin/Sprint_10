from selenium.webdriver.common.by import By


class TariffDriveLocators:

    TARIFF_EVERYDAY = [By.XPATH, "//div[text()= 'Повседневный']"]

    TARIFF_HIKING = [By.XPATH, "//div[text()= 'Походный']"]

    TARIFF_LUXURIOUS = [By.XPATH, "//div[text()= 'Роскошный']"]

    ADD_LICENSE_AND_ORDER = [
        By.XPATH,
        "//span[text()= 'Ввести права и забронировать']/parent::button",
    ]

    ADD_LICENSE_INPUT = [By.XPATH, "//div[contains(text(), 'Добавить права')]"]

    REQUIREMENTS_FOR_ORDER_DD = [
        By.XPATH,
        "//div[contains(text(), 'Требования к заказу')]",
    ]

    PAYMENT_METHOD_BTN = [By.CSS_SELECTOR, "div.pp-button.filled"]

    TITLE_CHECK_DOC = [By.XPATH, "//div[contains(text(), 'на проверку')]"]

    ACCEPTED_BTN = [By.XPATH, "//button[contains(text(), 'Принято')]"]
