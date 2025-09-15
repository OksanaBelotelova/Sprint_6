from pages.Order_page import OrderPage

class URL:
    test_url = 'https://qa-scooter.praktikum-services.ru'

class TestDataForFAQ:
    FIRST_ANSWER_TEXT = 'Сутки — 400 рублей. Оплата курьеру — наличными или картой.'
    SECOND_ANSWER_TEXT = 'Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим.'
    THIRD_ANSWER_TEX = 'Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30.'
    FOURTH_ANSWER_TEXT = 'Только начиная с завтрашнего дня. Но скоро станем расторопнее.'
    FIFTH_ANSWER_TEXT = 'Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010.'
    SIXTH_ANSWER_TEXT = 'Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится.'
    SEVENTH_ANSWER_TEXT = 'Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои.'
    EIGHT_ANSWER_TEXT = 'Да, обязательно. Всем самокатов! И Москве, и Московской области.'

class TestDataOrder:
    test_data = [
    (OrderPage.ORDER_HEADER_BUTTON, 'Мария', 'Иванова', 'Ул. Зеленая', OrderPage.PREOBRAZHENSKAYA_PLOSHCHAD_ST, '89814325678',
     OrderPage.CHOOSE_DATE_FIRST_TEST, OrderPage.CHOOSE_RENTAL_THREE_DAYS, OrderPage.BLACK_COLOR_CHECKBOX, 'Это тестовый заказ'),
    (OrderPage.ORDER_MIDDLE_BUTTON, 'Николай', 'Задорнов', 'Веселый проезд', OrderPage.MITINO_ST, '79994563322',
     OrderPage.CHOOSE_DATE_SECOND_TEST,  OrderPage.CHOOSE_RENTAL_FIVE_DAYS, OrderPage.GRAY_COLOR_CHECKBOX, 'Это второй тестовый заказ'),
    (OrderPage.ORDER_HEADER_BUTTON, 'Тарас', 'Бубнов', 'Главная площадь', OrderPage.UNIVERSITET_ST, '99887896655', OrderPage.CHOOSE_DATE_THIRD_TEST,
     OrderPage.CHOOSE_RENTAL_ONE_DAYS, OrderPage.GRAY_COLOR_CHECKBOX, '')

]
