import pytest
import allure


from pages.start_block import StartBlock
from pages.route_block import RouteBlock
from data import Data


class TestDrawingRouteSelectionBlock:

    @allure.title("Отрисовка блока с выбором маршрута при разных адресах")
    @allure.description(
        "Тест проверяет отрисовку блока с выбором маршрута при вводе двух разных предустановленных адресов в поля 'Откуда' и 'Куда'"
    )
    def test_drawing_route_selection_block_at_different_addresses(
        self, driver, open_base_page
    ):

        start_block = StartBlock(driver)

        with allure.step("Ввести адрес в поле 'Откуда'"):
            start_block.fill_from_input(Data.KHAMOVNICHESKIY_VAL_34)

        with allure.step("Ввести адрес в поле 'Куда'"):
            start_block.fill_where_input(Data.ZUBOVSKY_BULVAR_37)

        route_block = RouteBlock(driver)

        with allure.step(
            "Убедиться, что под выбором адресов отображается блок с выбором маршрута"
        ):
            assert route_block.is_block_with_route_visible() == True

    @allure.title("Отрисовка блока с выбором маршрута при одинаковых адресах")
    @allure.description(
        "Тест проверяет отрисовку блока с выбором маршрута при вводе двух одинаковых предустановленных адресов в поля 'Откуда' и 'Куда'"
    )
    def test_drawing_route_selection_block_with_identical_addresses(
        self, driver, open_base_page
    ):

        start_block = StartBlock(driver)

        with allure.step("Ввести адрес в поле 'Откуда'"):
            start_block.fill_from_input(Data.ZUBOVSKY_BULVAR_37)

        with allure.step("Ввести адрес в поле 'Куда'"):
            start_block.fill_where_input(Data.ZUBOVSKY_BULVAR_37)
            

        route_block = RouteBlock(driver)

        with allure.step(
            "Убедиться, что под выбором адресов отображается блок с выбором маршрута с текстом 'Авто Бесплатно В пути 0 мин.'"
        ):
            strs = route_block.get_result_text().split("\n")
            assert strs[0] == "Авто Бесплатно"
            assert strs[1] == "В пути 0 мин."
