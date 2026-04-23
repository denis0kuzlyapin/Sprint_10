from locators.route_block_locators import RouteBlockLocators
from pages.base_page import BasePage


class RouteBlock(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        self.locators = RouteBlockLocators()

    def is_point_where_visible(self):
        return self.is_element_visible(self.locators.POINT_MAP)

    def is_block_with_route_visible(self):
        return self.is_element_visible(self.locators.BLOCK_WITH_ROUTE)

    def is_mode_mine_visible(self):
        return self.is_element_visible(self.locators.MODE_MINE)

    def get_result_text(self):
        return self.get_text(self.locators.RESULT_TEXT)

    def get_class_state_tariff_auto(self):
        return self.get_button_state(self.locators.TARIFF_AUTO)

    def get_class_state_tariff_taxi(self):
        return self.get_button_state(self.locators.TARIFF_TAXI)

    def get_class_state_tariff_drive(self):
        return self.get_button_state(self.locators.TARIFF_DRIVE)

    def get_class_state_tariff_scooter(self):
        return self.get_button_state(self.locators.TARIFF_SCOOTER)

    def get_class_state_tariff_moto(self):
        return self.get_button_state(self.locators.TARIFF_MOTO)

    def get_class_state_tariff_on_foot(self):
        return self.get_button_state(self.locators.TARIFF_ON_FOOT)

    def get_class_state_book_a_car(self):
        return self.get_button_state(self.locators.BOOK_A_CAR)

    def get_class_state_optimal_mode(self):
        return self.get_button_state(self.locators.MODE_OPTIMAL)

    def get_class_state_mine_mode(self):
        return self.get_button_state(self.locators.MODE_MINE)

    def get_class_state_speedy_mode(self):
        return self.get_button_state(self.locators.MODE_SPEEDY)

    def is_call_taxi_btn_visible(self):
        return self.is_element_visible(self.locators.CALL_A_TAXI)

    def click_mode_optimal(self):
        self.click(self.locators.MODE_OPTIMAL)

    def click_mode_mine(self):
        self.click(self.locators.MODE_MINE)

    def click_mode_speedy(self):
        self.click(self.locators.MODE_SPEEDY)

    def click_call_taxi_btnl(self):
        self.click(self.locators.CALL_A_TAXI)

    def wait_clickable_call_taxi_btn(self):
        self.wait_clickable(self.locators.CALL_A_TAXI)

    def wait_clickable_book_a_car_btn(self):
        self.wait_clickable(self.locators.BOOK_A_CAR)
