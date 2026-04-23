from locators.order_taxi_block_locators import OrderTaxiBlockLocators
from pages.base_page import BasePage
from data import Data


class OrderTaxiBlock(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        self.locators = OrderTaxiBlockLocators()

    # Проверить активность одной из кнопок с тарифами
    def check_activity_of_one_of_tariffs(self):
        tariffs = [
            self.locators.WORK_TARIFF,
            self.locators.SLEEP_TARIFF,
            self.locators.VACATION_TARIFF,
            self.locators.TALKATIVE_TARIFF,
            self.locators.COMFORT_TARIFF,
            self.locators.GLOSSY_TARIFF,
        ]
        for t in tariffs:
            if self.get_button_state(t):
                return True
        return False
    
    def get_price_text(self):
        return self.get_text(self.locators.PRICE_WORK_TARIFF)

    # Навести курсор на информационную кнопку i и сравнить описание тарифа с ожидаемым
    def hover_over_inf_btn_work_tariff_and_verify_tooltip(self):
        self.click_work_tariff()
        self.hover(self.locators.WORK_TARIFF_INF_BTN)
        return Data.WORK_TARIFF_DESCRIPTION == self.get_text(
            self.locators.WORK_TARIFF_TOOLTIP
        )

    def hover_over_inf_btn_sleep_tariff_and_verify_tooltip(self):
        self.click_sleep_tariff()
        self.hover(self.locators.SLEEP_TARIFF_INF_BTN)
        return Data.SLEEP_TARIFF_DESCRIPTION == self.get_text(
            self.locators.SLEEP_TARIFF_TOOLTIP
        )

    def hover_over_inf_btn_vacation_tariff_and_verify_tooltip(self):
        self.click_vacation_tariff()
        self.hover(self.locators.VACATION_TARIFF_INF_BTN)
        return Data.VACATION_TARIFF_DESCRIPTION == self.get_text(
            self.locators.VACATION_TARIFF_TOOLTIP
        )

    def hover_over_inf_btn_talkative_tariff_and_verify_tooltip(self):
        self.click_talkative_tariff()
        self.hover(self.locators.TALKATIVE_TARIFF_INF_BTN)
        return Data.TALKATIVE_TARIFF_DESCRIPTION == self.get_text(
            self.locators.TALKATIVE_TARIFF_TOOLTIP
        )

    def hover_over_inf_btn_comfort_tariff_and_verify_tooltip(self):
        self.click_comfort_tariff()
        self.hover(self.locators.COMFORT_TARIFF_INF_BTN)
        return Data.COMFORT_TARIFF_DESCRIPTION == self.get_text(
            self.locators.COMFORT_TARIFF_TOOLTIP
        )

    def hover_over_inf_btn_glossy_tariff_and_verify_tooltip(self):
        self.click_glossy_tariff()
        self.hover(self.locators.GLOSSY_TARIFF_INF_BTN)
        return Data.GLOSSY_TARIFF_DESCRIPTION == self.get_text(
            self.locators.GLOSSY_TARIFF_TOOLTIP
        )

    # Нажать на тариф
    def click_work_tariff(self):
        self.click(self.locators.WORK_TARIFF)

    def click_sleep_tariff(self):
        self.click(self.locators.SLEEP_TARIFF)

    def click_vacation_tariff(self):
        self.click(self.locators.VACATION_TARIFF)

    def click_talkative_tariff(self):
        self.click(self.locators.TALKATIVE_TARIFF)

    def click_comfort_tariff(self):
        self.click(self.locators.COMFORT_TARIFF)

    def click_glossy_tariff(self):
        self.click(self.locators.GLOSSY_TARIFF)
    
    # Нажать на 'Требования к заказу'   
    def click_requirement(self):
        self.click(self.locators.REQUIRE_FOR_ORDER)

    def click_fill_number_and_order(self):
        self.click(self.locators.ORDER_BUTTON)

    # Проверить наличие полей
    def is_comment_input_visible(self):
        return self.is_element_visible(self.locators.COMMENT_INPUT)

    def is_phone_iput_visible(self):
        return self.is_element_visible(self.locators.PHONE_INPUT)

    def is_payment_method_visible(self):
        return self.is_element_visible(self.locators.PAYMENT_METHOD)

    def is_require_for_order_visible(self):
        return self.is_element_visible(self.locators.REQUIRE_FOR_ORDER)
    
    
      
    
