from selenium.webdriver.common.by import By


class RouteBlockLocators:
    POINT_MAP = [
        By.XPATH,
        "//ymaps[contains(@class, 'ymaps-2-1-79-route-pin__label-a')]",
    ]

    BLOCK_WITH_ROUTE = [By.CSS_SELECTOR, "div.type-picker.shown"]

    TARIFF_DRIVE = [By.XPATH, "//div[contains(@class, 'drive')]"]

    TARIFF_SCOOTER = [By.XPATH, "//div[@class='types-container']/div[5]"]

    TARIFF_MOTO = [By.XPATH, "//div[@class='types-container']/div[4]"]

    TARIFF_TAXI = [By.XPATH, "//div[@class='types-container']/div[3]"]

    TARIFF_ON_FOOT = [By.XPATH, "//div[@class='types-container']/div[2]"]

    TARIFF_AUTO = [By.XPATH, "//div[@class='types-container']/div[1]"]

    MODE_MINE = [By.XPATH, "//div[text()= 'Свой']"]

    MODE_SPEEDY = [By.XPATH, "//div[text()= 'Быстрый']"]

    MODE_OPTIMAL = [By.XPATH, "//div[text()= 'Оптимальный']"]

    BOOK_A_CAR = [By.XPATH, "//button[text()= 'Забронировать']"]

    CALL_A_TAXI = [By.XPATH, "//button[text()= 'Вызвать такси']"]

    # Текст вида транспорта
    RESULT_TEXT = (
        By.XPATH,
        "//div[contains(@class, 'results-container')]//div[contains(@class, 'text')]",
    )
