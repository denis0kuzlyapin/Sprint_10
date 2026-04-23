from selenium.webdriver.common.by import By


class CarIsBookedLocators:

    HEADER_CAR_IS_BOOKED = [By.XPATH, "//div[contains(text(), 'Машина забронирована')]"]

    HEADER_TIMER = [By.XPATH, "//div[@class= 'order-header-time']"]

    TITLE_FREE_WAITING = [By.XPATH, "//div[contains(text(), 'ожидание')]"]

    CAR_IS_BOOKED_IMG = [By.XPATH, "//img[@alt='Car']"]

    TARIFF_NAME = [
        By.XPATH,
        "//div[@class='order-body']//div[contains(@style, 'border-bottom')]//div[contains(@style, 'YS text')]",
    ]

    ADDRESS_CAR = [
        By.XPATH,
        "//div[contains(text(), 'Адрес машины')]/preceding-sibling::div",
    ]

    PRICE_CAR = [
        By.XPATH,
        "//div[contains(text(), 'Еще про поездку')]/following-sibling::div",
    ]
