from selenium.webdriver.common.by import By


# Окно ожидания машины(найденной) Такси
class ProcessedOrderLocators:

    CAR = [By.XPATH, "//img[@alt= 'Car']"]

    CAR_NUMBER = [By.XPATH, "//div[@class= 'number']"]
    
    AVATAR_DRIVER = [By.XPATH, "//div[@class='order-btn-rating']/following-sibling::img"]
