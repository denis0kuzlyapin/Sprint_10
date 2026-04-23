from locators.waiting_taxi_window_locators import WaitingTaxiLocators
from locators.base_page_locators import BaseLocators
from pages.base_page import BasePage


class WaitingTaxi(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        self.locators = WaitingTaxiLocators()
        self.base_locators = BaseLocators()

    def wait_for_waiting_window_to_disappear(self):
        self.wait_for_window_to_disappear(self.locators.SEARCH_CAR_WINDOW)

    def is_cansel_btn_visible(self):
        return self.is_element_visible(self.base_locators.CANCEL_BTN)

    def is_details_btn_visible(self):
        return self.is_element_visible(self.base_locators.DETAILS_BTN)

    def is_timer_visible(self):
        return self.is_element_visible(self.locators.TIMER)

    def get_text_title(self):
        return self.get_text(self.locators.SEARCH_CAR_WINDOW)
