from locators.start_block_locators import StartBlockLocators
from pages.base_page import BasePage


class StartBlock(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        self.locators = StartBlockLocators()

    def wait_clickable_input_from(self):
        self.wait_clickable(self.locators.FROM_LABEL)

    def fill_from_input(self, address_from):
        self.click(self.locators.FROM_LABEL)
        self.send_keys(self.locators.FROM_INPUT, address_from)

    def fill_where_input(self, address_where):
        self.click(self.locators.WHERE_LABEL)
        self.send_keys(self.locators.WHERE_INPUT, address_where)
