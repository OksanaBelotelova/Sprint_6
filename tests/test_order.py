import allure
import pytest
from pages.Order_page import OrderPage
from selenium.webdriver.support.wait import WebDriverWait
from data import TestDataOrder


class TestOrder:
    @allure.title('Проверка позитивного сценария заказа самоката')
    @allure.description('Проверка двух кнопок "Заказать", появления сообщения об успешном создании заказа, а также логотипов "Самоката" и "Яндекса"')
    @pytest.mark.parametrize("order_button, name, last_name, address, metro_st, phone, date, rental, color, comment", TestDataOrder.test_data)
    def test_scooter_order(self, driver, order_button, name, last_name, address, metro_st, phone, date, rental, color, comment):

        order = OrderPage(driver)
        
        order.scroll_to_element(order_button)
        order.click_order_button(order_button)
        order.fill_the_form(name, last_name, address, metro_st, phone, comment, date, rental, color)
        order.wait_until_clickable
        order.click_confirm_button()
        successful_message = order.get_successful_message()

        assert successful_message.is_displayed()

        order.click_status_button()
        order.click_scooter_logo()
        current_page = order.get_current_page()

        assert current_page == 'https://qa-scooter.praktikum-services.ru/'

        order.click_yandex_logo()
        order.switch_to_second_window()
        new_page = order.get_current_page()
        
        assert new_page == 'https://dzen.ru/?yredirect=true'
