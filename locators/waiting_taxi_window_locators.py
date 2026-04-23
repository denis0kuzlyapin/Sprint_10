from selenium.webdriver.common.by import By


# Окно с поиском машины Такси
class WaitingTaxiLocators:

    TIMER = [By.CSS_SELECTOR, "div.order-header-time"]

    SEARCH_CAR_WINDOW = [By.XPATH, "//div[contains(text(),'Поиск машины')]"]
