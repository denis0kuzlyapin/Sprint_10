from selenium.webdriver.common.by import By


class StartBlockLocators:
    FROM_LABEL = [By.XPATH, "//label[contains(text(), 'Откуда')]"]
    WHERE_LABEL = [By.XPATH, "//label[contains(text(), 'Куда')]"]
    
    FROM_INPUT = [By.CSS_SELECTOR, "input#from.input"]
    WHERE_INPUT = [By.CSS_SELECTOR, "input#to.input"]
