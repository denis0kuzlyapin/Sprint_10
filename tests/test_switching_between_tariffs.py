import allure

from pages.route_block import RouteBlock
from pages.start_block import StartBlock
from data import Data


class TestSwitchingBetweenTariffs:

    @allure.title("Переключение между видами маршрута Оптимальный и Быстрый")
    @allure.description(
        "Тест проверяет, что при переключении между видами маршрута (Оптимальный\Быстрый) происходит смена активного таба и пересчет времени и стоимости маршрута"
    )
    def test_switching_between_optimal_and_speedy_route_types(
        self, driver, open_base_page
    ):
        start_block = StartBlock(driver)

        with allure.step("Ввести адрес в поле 'Откуда'"):
            start_block.fill_from_input(Data.KHAMOVNICHESKIY_VAL_34)

        with allure.step("Ввести адрес в поле 'Куда'"):
            start_block.fill_where_input(Data.ZUBOVSKY_BULVAR_37)

        route_block = RouteBlock(driver)

        with allure.step("Сохранить расчет времени и стоимости маршрута"):
            price_and_time_speedy = route_block.get_result_text().split("\n")

        with allure.step("Нажать 'Оптимальный'"):
            route_block.click_mode_optimal()

        with allure.step("Проверить активность кнопки 'Оптимальный'"):
            state_mode_optimal_active = route_block.get_class_state_optimal_mode()

        with allure.step("Проверить активность кнопки 'Быстрый'"):
            state_mode_speedy_disable = route_block.get_class_state_speedy_mode()

        with allure.step("Сохранить расчет времени и стоимости маршрута"):
            price_and_time_optimal = route_block.get_result_text().split("\n")

        with allure.step(
            "Проверить активность кнопки 'Такси' в маршруте вида 'Оптимальный'"
        ):
            state_tariff_taxi_disable = route_block.get_class_state_tariff_taxi()

        with allure.step(
            "Проверить активность кнопки 'Авто' в маршруте вида 'Оптимальный'"
        ):
            state_tariff_auto_active = route_block.get_class_state_tariff_auto()

        with allure.step("Нажать 'Быстрый'"):
            route_block.click_mode_speedy()
            route_block.wait_clickable_call_taxi_btn()

        with allure.step("Проверить активность кнопки 'Оптимальный'"):
            state_mode_optimal_disabled = route_block.get_class_state_optimal_mode()

        with allure.step("Проверить активность кнопки 'Быстрый'"):
            state_mode_speedy_active = route_block.get_class_state_speedy_mode()

        with allure.step(
            "Проверить активность кнопки 'Такси' в маршруте вида 'Быстрый'"
        ):
            state_tariff_taxi_active = route_block.get_class_state_tariff_taxi()

        with allure.step(
            "Убедиться, что произошел перерасчет времени и стоимости маршрута"
        ):
            assert price_and_time_speedy != price_and_time_optimal

        with allure.step(
            "Убедиться, что кнопка Оптимальный стала активна после нажатия на Оптимальный"
        ):
            assert "active" in state_mode_optimal_active

        with allure.step(
            "Убедиться, что кнопка Такси стала неактивна после смены на Оптимальный"
        ):
            assert "disabled" in state_tariff_taxi_disable

        with allure.step(
            "Убедиться, что кнопка Быстрый  стала неактивна после смены на Оптимальный"
        ):

            assert "active" not in state_mode_speedy_disable

        with allure.step(
            "Убедиться, что кнопка Авто стала активна после смены на Оптимальный"
        ):
            assert "active" in state_tariff_auto_active

        with allure.step(
            "Убедиться, что кнопка Такси стала активна после смены на Быстрый"
        ):
            assert "active" in state_tariff_taxi_active

        with allure.step(
            "Убедиться, что кнопка Быстрый стала активна после нажатия на Быстрый"
        ):
            assert "active" in state_mode_speedy_active

        with allure.step(
            "Убедиться, что кнопка Оптимальный стала неактивна после смены на Быстрый"
        ):
            assert "active" not in state_mode_optimal_disabled

        with allure.step("Убедиться, что кнопка 'Вызвать такси' доступна для нажатия"):
            assert route_block.is_call_taxi_btn_visible() == True

    @allure.title("Переключение на вид маршрута Свой")
    @allure.description(
        "Тест проверяет, что при переключении на вид маршрута 'свой' происходит смена активного таба и активирует все тарифы"
    )
    def test_switching_on_mine_mode_all_tariffs_have_been_activated(
        self, driver, open_base_page
    ):
        start_block = StartBlock(driver)

        with allure.step("Ввести адрес в поле 'Откуда'"):
            start_block.fill_from_input(Data.KHAMOVNICHESKIY_VAL_34)

        with allure.step("Ввести адрес в поле 'Куда'"):
            start_block.fill_where_input(Data.ZUBOVSKY_BULVAR_37)

        route_block = RouteBlock(driver)

        with allure.step("Нажать 'Свой'"):
            route_block.click_mode_mine()
            route_block.wait_clickable_call_taxi_btn()

        with allure.step(
            "Убедиться, что кнопка Быстрый стала неактивна после смены на Свой"
        ):

            assert "active" not in route_block.get_class_state_speedy_mode()

        with allure.step("Проверить активность кнопки 'Свой'"):
            assert "active" in route_block.get_class_state_mine_mode()

        with allure.step("Проверить активность кнопки 'Такси'"):
            assert "disabled" not in route_block.get_class_state_tariff_taxi()

        with allure.step("Проверить активность кнопки 'Авто'"):
            assert "disabled" not in route_block.get_class_state_tariff_auto()

        with allure.step("Проверить активность кнопки 'Пешком'"):
            assert "disabled" not in route_block.get_class_state_tariff_on_foot()

        with allure.step("Проверить активность кнопки 'Мото'"):
            assert "disabled" not in route_block.get_class_state_tariff_moto()

        with allure.step("Проверить активность кнопки 'Самокат'"):
            assert "disabled" not in route_block.get_class_state_tariff_scooter()

        with allure.step("Проверить активность кнопки 'Драйв'"):
            assert "disabled" not in route_block.get_class_state_tariff_drive()
