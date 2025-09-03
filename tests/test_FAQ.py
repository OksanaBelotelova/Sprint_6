import allure
import pytest
from pages.FAQ import FAQ


class TestFAQ:
    @allure.title('Проверка раздела "Вопросы о важном"')
    @allure.description('На странице находим раздел "Вопросы о важном" и проверяем, что при нажатии на стрелочку, открывается соответствующий текст')
    @pytest.mark.parametrize("arrow, answer, expected_text",
                             [
                            (FAQ.FAQ_FIRST_BUTTON, FAQ.FAQ_FIRST_ANSWER, 'Сутки — 400 рублей. Оплата курьеру — наличными или картой.'), 
                            (FAQ.FAQ_SECOND_BUTTON, FAQ.FAQ_SECOND_ANSWER, 'Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим.'),
                            (FAQ.FAQ_THIRD_BUTTON, FAQ.FAQ_THIRD_ANSWER, 'Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30.'),
                            (FAQ.FAQ_FOURTH_BUTTON, FAQ.FAQ_FOURTH_ANSWER,'Только начиная с завтрашнего дня. Но скоро станем расторопнее.'), 
                            (FAQ.FAQ_FIFTH_BUTTON, FAQ.FAQ_FIFTH_ANSWER, 'Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010.'),
                            (FAQ.FAQ_SIXTH_BUTTON, FAQ.FAQ_SIXTH_ANSWER, 'Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится.'),
                            (FAQ.FAQ_SEVENTH_BUTTON, FAQ.FAQ_SEVENTH_ANSWER, 'Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои.'),
                            (FAQ.FAQ_EIGHT_BUTTON, FAQ.FAQ_EIGHT_ANSWER,  'Да, обязательно. Всем самокатов! И Москве, и Московской области.')
    ])
    def test_check_FAQ_answer(self, driver, arrow, answer, expected_text):
        
        faq = FAQ(driver)
        faq.scroll_to_FAQ()
        faq.click_arrow_button(arrow)
        current_text = faq.get_answer_text(answer)
        assert current_text == expected_text
        
    
