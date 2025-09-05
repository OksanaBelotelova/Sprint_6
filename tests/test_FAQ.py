import allure
import pytest
from pages.FAQ import FAQ
from data import TestDataForFAQ

class TestFAQ:
    @allure.title('Проверка раздела "Вопросы о важном"')
    @allure.description('На странице находим раздел "Вопросы о важном" и проверяем, что при нажатии на стрелочку, открывается соответствующий текст')
    @pytest.mark.parametrize("arrow, answer, expected_text",
                             [
                            (FAQ.FAQ_FIRST_BUTTON, FAQ.FAQ_FIRST_ANSWER, TestDataForFAQ.FIRST_ANSWER_TEXT), 
                            (FAQ.FAQ_SECOND_BUTTON, FAQ.FAQ_SECOND_ANSWER,TestDataForFAQ.SECOND_ANSWER_TEXT ),
                            (FAQ.FAQ_THIRD_BUTTON, FAQ.FAQ_THIRD_ANSWER,TestDataForFAQ.THIRD_ANSWER_TEX ),
                            (FAQ.FAQ_FOURTH_BUTTON, FAQ.FAQ_FOURTH_ANSWER,TestDataForFAQ.FOURTH_ANSWER_TEXT), 
                            (FAQ.FAQ_FIFTH_BUTTON, FAQ.FAQ_FIFTH_ANSWER, TestDataForFAQ.FIFTH_ANSWER_TEXT),
                            (FAQ.FAQ_SIXTH_BUTTON, FAQ.FAQ_SIXTH_ANSWER, TestDataForFAQ.SIXTH_ANSWER_TEXT),
                            (FAQ.FAQ_SEVENTH_BUTTON, FAQ.FAQ_SEVENTH_ANSWER,TestDataForFAQ.SEVENTH_ANSWER_TEXT),
                            (FAQ.FAQ_EIGHT_BUTTON, FAQ.FAQ_EIGHT_ANSWER, TestDataForFAQ.EIGHT_ANSWER_TEXT)
    ])
    def test_check_FAQ_answer(self, driver, arrow, answer, expected_text):
        
        faq = FAQ(driver)
        faq.scroll_to_element(arrow)
        faq.click_arrow_button(arrow)
        current_text = faq.get_answer_text(answer)
        assert current_text == expected_text
        
    
