from selenium.webdriver.common.by import By


# Окно ожидания машины(найденной) Такси
class ProcessedOrderLocators:

    PROCESSED_ORDER_WINDOW = [By.XPATH, "//div[@class='order-body']"]

    TITLE_PROCESS_WINDOW = [By.XPATH, "//div[contains(@class, 'order-header-title')]"]

    CAR = [By.XPATH, "//img[@alt= 'Car']"]

    CAR_NUMBER = [By.XPATH, "//div[@class= 'number']"]

    AVATAR_DRIVER = [
        By.XPATH,
        "//div[@class='order-btn-rating']/following-sibling::img",
    ]

    NAME_DRIVER = [
        By.XPATH,
        "//div[@class='order-btn-rating']/parent::div/following-sibling::div",
    ]

    RATING_DRIVER = [By.XPATH, "//div[@class='order-btn-rating']"]
