from selenium.webdriver.common.by import By


class DeatailsOrderLocators:

    SUBMISSIONS_ADRESS = [
        By.XPATH,
        "//div[text()='Адрес подачи']/preceding-sibling::div",
    ]

    DESTINATION_ADDRESS = [
        By.XPATH,
        "//div[text()='Адрес назначения']/preceding-sibling::div",
    ]

    DESTINATION_ADDRESS = [
        By.XPATH,
        "//div[text()='Адрес назначения']/preceding-sibling::div",
    ]

    PAYMENT_METHOD = [By.XPATH, "//div[text()='Способ оплаты']/preceding-sibling::div"]

    COST = [By.XPATH, "//div[contains(text(), 'Стоимость')]"]
