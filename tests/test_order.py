import allure
import pytest
from pages.Order_page import OrderPage
from selenium.webdriver.support.wait import WebDriverWait

test_data = [
    (OrderPage.ORDER_HEADER_BUTTON, 'Мария', 'Иванова', 'Ул. Зеленая', OrderPage.PREOBRAZHENSKAYA_PLOSHCHAD_ST, '89814325678',
     OrderPage.CHOOSE_DATE_FIRST_TEST, OrderPage.CHOOSE_RENTAL_THREE_DAYS, OrderPage.BLACK_COLOR_CHECKBOX, 'Это тестовый заказ'),
    (OrderPage.ORDER_MIDDLE_BUTTON, 'Николай', 'Задорнов', 'Веселый проезд', OrderPage.MITINO_ST, '79994563322',
     OrderPage.CHOOSE_DATE_SECOND_TEST,  OrderPage.CHOOSE_RENTAL_FIVE_DAYS, OrderPage.GRAY_COLOR_CHECKBOX, 'Это второй тестовый заказ'),
    (OrderPage.ORDER_HEADER_BUTTON, 'Тарас', 'Бубнов', 'Главная площадь', OrderPage.UNIVERSITET_ST, '99887896655', OrderPage.CHOOSE_DATE_THIRD_TEST,
     OrderPage.CHOOSE_RENTAL_ONE_DAYS, OrderPage.GRAY_COLOR_CHECKBOX, '')

]

class TestOrder:
    @allure.title('Проверка позитивного сценария заказа самоката')
    @allure.description('Проверка двух кнопок "Заказать", появления сообщения об успешном создании заказа, а также логотипов "Самоката" и "Яндекса"')
    @pytest.mark.parametrize("order_button, name, last_name, address, metro_st, phone, date, rental, color, comment", test_data)
    def test_scooter_order(self, driver, order_button, name, last_name, address, metro_st, phone, date, rental, color, comment):

        order = OrderPage(driver)
        
        order.scroll_to_element(order_button)
        order.click_order_button(order_button)
        order.fill_the_form(name, last_name, address, metro_st, phone, comment, date, rental, color)
        order.click_confirm_button()
        successful_message = order.get_successful_message()

        assert successful_message.is_displayed()

        order.click_status_button()
        order.click_scooter_logo()

        assert driver.current_url == 'https://qa-scooter.praktikum-services.ru/'

        order.click_yandex_logo()

        order.switch_to_second_window()

        assert driver.current_url == 'https://dzen.ru/?yredirect=true'
