from selenium.webdriver.common.by import By


class BaseLocators:

    CANCEL_BTN = [By.XPATH, "//div[text()='Отменить']/preceding-sibling::button"]

    DETAILS_BTN = [By.XPATH, "//div[text()='Детали']/preceding-sibling::button"]

    ORDER_WINDOW = [By.XPATH, "//div[@class= 'order-body']"]

    HEADER_ORDER = [By.XPATH, "//div[@class= 'order-header-title']"]

    SLAIDER = [By.XPATH, "//span[@class='slider round']"]
