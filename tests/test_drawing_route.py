import pytest
import allure


from pages.start_block import StartBlock
from pages.route_block import RouteBlock
from data import Data


class TestDrawingRoute:

    @allure.title("Отрисовка маршрута")
    @allure.description(
        "Тест проверяет построение маршрута при вводе двух разных предустановленных адресов в поля 'Откуда' и 'Куда'"
    )
    def test_drawing_route_start_and_end_points_route_displayed(
        self, driver, open_base_page
    ):

        start_block = StartBlock(driver)

        with allure.step("Ввести адрес в поле 'Откуда'"):
            start_block.fill_from_input(Data.KHAMOVNICHESKIY_VAL_34)

        with allure.step("Ввести адрес в поле 'Куда'"):
            start_block.fill_where_input(Data.ZUBOVSKY_BULVAR_37)

        itinerary_block = RouteBlock(driver)

        with allure.step(
            "Убедиться, что на карте отображаются две точки начала и конца маршрута"
        ):
            assert itinerary_block.is_point_where_visible() == True
