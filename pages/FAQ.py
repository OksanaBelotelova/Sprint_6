from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import allure

class FAQ:
    FAQ_FIRST_BUTTON = [By.ID,'accordion__heading-0']
    FAQ_SECOND_BUTTON = [By.ID,'accordion__heading-1']
    FAQ_THIRD_BUTTON = [By.ID,'accordion__heading-2']
    FAQ_FOURTH_BUTTON = [By.ID,'accordion__heading-3']
    FAQ_FIFTH_BUTTON = [By.ID, 'accordion__heading-4']
    FAQ_SIXTH_BUTTON = [By.ID, 'accordion__heading-5']
    FAQ_SEVENTH_BUTTON = [By.ID, 'accordion__heading-6']
    FAQ_EIGHT_BUTTON = [By.ID, 'accordion__heading-7']
    FAQ_FIRST_ANSWER = [By.ID, 'accordion__panel-0']
    FAQ_SECOND_ANSWER = [By.ID, 'accordion__panel-1']
    FAQ_THIRD_ANSWER = [By.ID, 'accordion__panel-2']
    FAQ_FOURTH_ANSWER = [By.ID, 'accordion__panel-3']
    FAQ_FIFTH_ANSWER = [By.ID, 'accordion__panel-4']
    FAQ_SIXTH_ANSWER = [By.ID, 'accordion__panel-5']
    FAQ_SEVENTH_ANSWER = [By.ID, 'accordion__panel-6']
    FAQ_EIGHT_ANSWER = [By.ID, 'accordion__panel-7']


    def __init__(self, driver):
        self.driver = driver
    
    @allure.step('Перейди в раздел "Вопросы о Важном"')
    def scroll_to_FAQ(self):
        FAQ_section = self.driver.find_element(*self.FAQ_FIRST_BUTTON) 
        self.driver.execute_script("arguments[0].scrollIntoView();",FAQ_section) 
    
    @allure.step('Нажми на стрелочку')
    def click_arrow_button(self, arrow):
        WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable(arrow))
        self.driver.find_element(*arrow).click()
    
    @allure.step('Проверь текст ответа')
    def get_answer_text(self,answer):
        return self.driver.find_element(*answer).text

        


       

    
