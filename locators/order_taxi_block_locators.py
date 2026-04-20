from selenium.webdriver.common.by import By


class OrderTaxiBlock:

    WORK_TARIFF = [By.XPATH, "//div[@class='tcard-title' and text()='Рабочий']/.."]
    SLEEP_TARIFF = [By.XPATH, "//div[@class='tcard-title' and text()='Сонный']/.."]
    VACATION_TARIFF = [
        By.XPATH,
        "//div[@class='tcard-title' and text()='Отпускной']/..",
    ]
    TALKATIVE_TARIFF = [
        By.XPATH,
        "//div[@class='tcard-title' and text()='Разговорчивый']/..",
    ]
    COMFORT_TARIFF = [
        By.XPATH,
        "//div[@class='tcard-title' and text()='Утешительный']/..",
    ]
    GLOSSY_TARIFF = [By.XPATH, "//div[@class='tcard-title' and text()='Глянцевый']/.."]

    PHONE_INPUT = [By.CSS_SELECTOR, "div.np-text"]
    PAYMENT_METHOD = [By.CSS_SELECTOR, "div.pp-button.filled"]
    COMMENT_INPUT = [By.XPATH, "//input[@id= 'comment']"]

    ORDER_BUTTON = [By.CSS_SELECTOR, "button.smart-button"]
