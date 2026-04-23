from locators.processed_order_window_locators import ProcessedOrderLocators
from pages.base_page import BasePage
from locators.base_page_locators import BaseLocators


class ProcessedOrder(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        self.locators = ProcessedOrderLocators()
        self.base_locators = BaseLocators()

    def get_text_title(self):
        return self.get_text(self.locators.TITLE_PROCESS_WINDOW)

    def is_car_img_visible(self):
        return self.is_element_visible(self.locators.CAR)

    def is_cansel_btn_visible(self):
        return self.is_element_visible(self.base_locators.CANCEL_BTN)

    def is_details_btn_visible(self):
        return self.is_element_visible(self.base_locators.DETAILS_BTN)

    def is_avatar_driver_visible(self):
        return self.is_element_visible(self.locators.AVATAR_DRIVER)

    def is_name_driver_visible(self):
        return self.is_element_visible(self.locators.NAME_DRIVER)

    def is_rating_driver_visible(self):
        return self.is_element_visible(self.locators.RATING_DRIVER)

    def is_car_img_visible(self):
        return self.is_element_visible(self.locators.CAR)

    def is_number_car_visible(self):
        return self.is_element_visible(self.locators.CAR_NUMBER)

    def click_details(self):
        self.click(self.base_locators.DETAILS_BTN)

    def click_cansel_btn(self):
        self.click(self.base_locators.CANCEL_BTN)

    def wait_for_processed_window_to_disappear(self):
        self.wait_for_window_to_disappear(self.locators.PROCESSED_ORDER_WINDOW)