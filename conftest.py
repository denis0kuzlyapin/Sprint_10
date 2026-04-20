import pytest
from constants import Url

from helpers import BrowserFactory
from pages.base_page import BasePage
from pages.start_block import StartBlock


@pytest.fixture(params=["chrome"])
def driver(request):

    driver = BrowserFactory.get_driver(request.param, headless=False)
    driver.delete_all_cookies()
    yield driver
    driver.quit()


@pytest.fixture()
def open_base_page(driver):
    base_page = BasePage(driver)
    base_page.open_page(Url.BASE_URL)
    start_block = StartBlock(driver)
    start_block.wait_clickable_input_from()
