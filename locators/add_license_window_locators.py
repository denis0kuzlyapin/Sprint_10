from selenium.webdriver.common.by import By


class DeatailsOrderLocators:

    ADD_BTN = [By.XPATH, "//button[text()= 'Добавить']"]

    CANSEL_BTN = [
        By.XPATH,
        "//button[text()= 'Добавить']/following-sibling::button[text()= 'Отмена']",
    ]

    FIRST_NAME_INPUT = [By.XPATH, "//input[@name='firstName']"]

    LAST_NAME_INPUT = [By.XPATH, "//input[@name='lastName']"]

    BIRTH_DATE_INPUT = [By.XPATH, "//input[@name='birthDate']"]

    NUMBER_INPUT = [By.XPATH, "//input[@name='number']"]
