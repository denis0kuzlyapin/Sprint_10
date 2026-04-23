from locators.deatails_order_window_locators import DeatailsOrderLocators
from locators.base_page_locators import BaseLocators
from pages.base_page import BasePage


class DeatailsOrder(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        self.locators = DeatailsOrderLocators()
        self.base_locators = BaseLocators()

    def wait_visible_submissions_adress(self, timeout=10):
        return self.wait_visible(self.locators.SUBMISSIONS_ADRESS)

    def is_destination_visible(self):
        return self.is_element_visible(self.locators.DESTINATION_ADDRESS)

    def is_submissions_visible(self):
        return self.is_element_visible(self.locators.SUBMISSIONS_ADRESS)

    def is_payment_method_visible(self):
        return self.is_element_visible(self.locators.PAYMENT_METHOD)

    def get_cost_text(self):
        return self.get_text(self.locators.COST)
