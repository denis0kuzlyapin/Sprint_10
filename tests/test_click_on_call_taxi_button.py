import allure
import pytest

from pages.start_block import StartBlock
from pages.route_block import RouteBlock
from pages.order_taxi_block import OrderTaxiBlock
from pages.waiting_taxi_window import WaitingTaxi
from pages.processed_order_window import ProcessedOrder
from pages.deatails_order_window import DeatailsOrder
from data import Data


class TestDrawingRouteSelectionBlock:

    @allure.title(
        "Отрисовка блока с выбором тарифа такси по нажатии на 'Вызвать такси'"
    )
    @allure.description(
        "Тест проверяет отрисовку блока с выбором тарифа такси при вводе двух разных предустановленных адресов в поля 'Откуда' и 'Куда'и нажатии на 'Вызвать такси' "
    )
    def test_click_call_taxi_button_one_of_tariffs_has_become_active(
        self, driver, open_base_page
    ):

        start_block = StartBlock(driver)

        with allure.step("Ввести адрес в поле 'Откуда'"):
            start_block.fill_from_input(Data.KHAMOVNICHESKIY_VAL_34)

        with allure.step("Ввести адрес в поле 'Куда'"):
            start_block.fill_where_input(Data.ZUBOVSKY_BULVAR_37)

        route_block = RouteBlock(driver)

        with allure.step("Нажать 'Вызвать такси'"):
            route_block.wait_clickable_call_taxi_btn()
            route_block.click_call_taxi_btnl()

        order_taxi = OrderTaxiBlock(driver)

        with allure.step("Првоерить, что активен один из тарифов'"):
            assert order_taxi.check_activity_of_one_of_tariffs()

    @allure.title(
        "Отрисовка блока с выбором тарифа такси по нажатии на 'Вызвать такси'"
    )
    @allure.description(
        "Тест проверяет отрисовку блока с выбором тарифа такси при вводе двух разных предустановленных адресов в поля 'Откуда' и 'Куда'и нажатии на 'Вызвать такси' "
    )
    @pytest.mark.xfail(
        reason="Баг AAA-001: перепутаны подсказки Сонный и Разговорчивый"
    )
    def test_click_on_call_taxi_button_tariff_block_has_been_drawn(
        self, driver, open_base_page
    ):

        start_block = StartBlock(driver)

        with allure.step("Ввести адрес в поле 'Откуда'"):
            start_block.fill_from_input(Data.KHAMOVNICHESKIY_VAL_34)

        with allure.step("Ввести адрес в поле 'Куда'"):
            start_block.fill_where_input(Data.ZUBOVSKY_BULVAR_37)

        route_block = RouteBlock(driver)

        with allure.step("Нажать 'Вызвать такси'"):
            route_block.wait_clickable_call_taxi_btn()
            route_block.click_call_taxi_btnl()

        order_taxi = OrderTaxiBlock(driver)

        with allure.step(
            "Проверить тултип у каждого тарифа и сверить все ожидаемые поля'"
        ):

            assert (
                order_taxi.hover_over_inf_btn_work_tariff_and_verify_tooltip() == True
            )

            assert (
                order_taxi.hover_over_inf_btn_vacation_tariff_and_verify_tooltip()
                == True
            )

            assert (
                order_taxi.hover_over_inf_btn_comfort_tariff_and_verify_tooltip()
                == True
            )

            assert (
                order_taxi.hover_over_inf_btn_glossy_tariff_and_verify_tooltip() == True
            )

            assert order_taxi.is_comment_input_visible() == True

            assert order_taxi.is_phone_iput_visible() == True

            assert order_taxi.is_payment_method_visible() == True

            assert order_taxi.is_require_for_order_visible() == True

            assert (
                order_taxi.hover_over_inf_btn_talkative_tariff_and_verify_tooltip()
                == True
            )

            assert (
                order_taxi.hover_over_inf_btn_sleep_tariff_and_verify_tooltip() == True
            )

    @pytest.mark.xfail(reason="Баг XXX-002: кнопка 'Отменить' не работает")
    def test_full_taxi_booking_flow_with_work_tariff_laptop_table_and_cancel(
        self, driver, open_base_page
    ):
        start_block = StartBlock(driver)
        order_taxi = OrderTaxiBlock(driver)
        wait_taxi = WaitingTaxi(driver)
        process_order = ProcessedOrder(driver)
        details_window = DeatailsOrder(driver)

        with allure.step("Ввести адрес в поле 'Откуда'"):
            start_block.fill_from_input(Data.KHAMOVNICHESKIY_VAL_34)

        with allure.step("Ввести адрес в поле 'Куда'"):
            start_block.fill_where_input(Data.ZUBOVSKY_BULVAR_37)

        route_block = RouteBlock(driver)

        with allure.step("Нажать 'Вызвать такси'"):
            route_block.wait_clickable_call_taxi_btn()
            route_block.click_call_taxi_btnl()

        with allure.step("Нажать на тариф 'Рабочий'"):
            order_taxi.click_work_tariff()

        with allure.step("Нажать 'Требования к заказу'"):
            order_taxi.click_requirement()

        with allure.step("Нажать на переключатель 'Столик для ноутбука'"):
            order_taxi.click_slaider()

        with allure.step("Сохранить стоимость под тарифом 'Рабочий'"):
            price_before = order_taxi.get_price_text().split("\n")

        with allure.step("Нажать на 'Ввести номер и заказать'"):
            order_taxi.click_fill_number_and_order()

        with allure.step(
            "Сохранить элементы, появившиеся в окне 'Поиск машины' и текст заголовка"
        ):
            title_wait_car = wait_taxi.get_text_title()
            cansel_in_wait_windows = wait_taxi.is_cansel_btn_visible()
            details_in_wait_windows = wait_taxi.is_details_btn_visible()
            timer = wait_taxi.is_timer_visible()

        with allure.step("Дождаться окончания таймера (скрытие окна 'Поиск машины')"):
            wait_taxi.wait_for_waiting_window_to_disappear()

        with allure.step(
            "Сохранить элементы, появившиеся в окне 'n мин. и приедет' и текст заголовка"
        ):
            title_process = process_order.get_text_title()
            number_car = process_order.is_number_car_visible()
            img_car = process_order.is_car_img_visible()
            avatar_driver = process_order.is_avatar_driver_visible()
            name_driver = process_order.is_name_driver_visible()
            rating_driver = process_order.is_rating_driver_visible()
            cansel_in_process_window = wait_taxi.is_cansel_btn_visible()
            details_in_process_window = wait_taxi.is_details_btn_visible()

        with allure.step("Нажать 'Детали"):
            process_order.click_details()
            details_window.wait_visible_submissions_adress()

        with allure.step("Сохранить стоимость из деталей поездки"):
            price_after = details_window.get_cost_text().split("\n")

        with allure.step("Нажать 'Отменить'"):
            process_order.click_cansel_btn()

        with allure.step("Дождаться закрытия окна с ожиданием машины"):
            process_order.wait_for_processed_window_to_disappear()

        with allure.step(
            "Убедиться, что в деталях заказа указана стоимость, которая была при выборе тарифа"
        ):
            assert price_before[0] == price_after[1]

        with allure.step(
            "Проверить, что все требуемые элементы и заголовки окон появлялись в тесте"
        ):
            assert title_wait_car == Data.SEARCH_CAR_WINDOW_TITLE
            assert title_process == Data.PROCESS_WINDOW_TITLE
            assert cansel_in_wait_windows
            assert timer
            assert number_car
            assert img_car
            assert avatar_driver
            assert name_driver
            assert rating_driver
            assert cansel_in_process_window
            assert details_in_process_window
