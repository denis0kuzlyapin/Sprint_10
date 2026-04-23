from selenium.webdriver.common.by import By


class OrderTaxiBlockLocators:

    # Название тарифа и цены
    WORK_TARIFF = [By.XPATH, "//div[@class='tcard-title' and text()='Рабочий']/.."]
    PRICE_WORK_TARIFF = [
        By.XPATH,
        "//div[text()='Рабочий']//following-sibling::div[@class ='tcard-price']",
    ]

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
    REQUIRE_FOR_ORDER = [By.XPATH, "//div[@class='reqs-header']"]

    ORDER_BUTTON = [By.CSS_SELECTOR, "button.smart-button"]

    WORK_TARIFF_TOOLTIP = [
        By.XPATH,
        "//div[@id='tariff-card-0']//div[@class='i-dPrefix']",
    ]
    SLEEP_TARIFF_TOOLTIP = [
        By.XPATH,
        "//div[@id='tariff-card-1']//div[@class='i-dPrefix']",
    ]
    VACATION_TARIFF_TOOLTIP = [
        By.XPATH,
        "//div[@id='tariff-card-2']//div[@class='i-dPrefix']",
    ]
    TALKATIVE_TARIFF_TOOLTIP = [
        By.XPATH,
        "//div[@id='tariff-card-3']//div[@class='i-dPrefix']",
    ]
    COMFORT_TARIFF_TOOLTIP = [
        By.XPATH,
        "//div[@id='tariff-card-4']//div[@class='i-dPrefix']",
    ]
    GLOSSY_TARIFF_TOOLTIP = [
        By.XPATH,
        "//div[@id='tariff-card-5']//div[@class='i-dPrefix']",
    ]

    WORK_TARIFF_INF_BTN = [By.XPATH, "//button[@data-for='tariff-card-0']"]
    SLEEP_TARIFF_INF_BTN = [By.XPATH, "//button[@data-for='tariff-card-1']"]
    VACATION_TARIFF_INF_BTN = [By.XPATH, "//button[@data-for='tariff-card-2']"]
    TALKATIVE_TARIFF_INF_BTN = [By.XPATH, "//button[@data-for='tariff-card-3']"]
    COMFORT_TARIFF_INF_BTN = [By.XPATH, "//button[@data-for='tariff-card-4']"]
    GLOSSY_TARIFF_INF_BTN = [By.XPATH, "//button[@data-for='tariff-card-5']"]
