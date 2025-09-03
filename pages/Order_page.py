import allure
from selenium.webdriver.common.by import By
from pages.Base_page import BasePage
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class OrderPage(BasePage):
    NAME_FIELD = [By. XPATH, './/input[@placeholder = "* Имя"]']
    LAST_NAME_FIELD = [By. XPATH, './/input[@placeholder = "* Фамилия"]']
    ADDRESS_FIELD = [By. XPATH, './/input[@placeholder = "* Адрес: куда привезти заказ"]']
    METRO_FIELD = [By. XPATH, './/input[@placeholder = "* Станция метро"]']
    PREOBRAZHENSKAYA_PLOSHCHAD_ST = [By. XPATH, './/div[text()="Преображенская площадь"]']
    MITINO_ST = [By. XPATH, './/div[text()="Митино"]']
    UNIVERSITET_ST = [By. XPATH, './/div[text()="Университет"]']
    PHONE_NUMBER_FIELD = [By. XPATH, './/input[@placeholder = "* Телефон: на него позвонит курьер"]']
    NEXT_BUTTON = [By. XPATH, './/button[text() = "Далее"]']
    DATE_FIELD = [By. XPATH, './/input[@placeholder = "* Когда привезти самокат"]']
    CHOOSE_DATE_FIRST_TEST = [By. XPATH, './/div[@aria-label = "Choose среда, 17-е сентября 2025 г."]']
    CHOOSE_DATE_SECOND_TEST = [By. XPATH, './/div[@aria-label = "Choose вторник, 23-е сентября 2025 г."]']
    CHOOSE_DATE_THIRD_TEST = [By. XPATH, './/div[@aria-label = "Choose суббота, 27-е сентября 2025 г."]']
    RENTAL_DROPDOWN = [By.CLASS_NAME, 'Dropdown-placeholder']
    CHOOSE_RENTAL_THREE_DAYS = [By.XPATH, './/div[text() = "трое суток"]']
    CHOOSE_RENTAL_FIVE_DAYS = [By.XPATH, './/div[text() = "пятеро суток"]']
    CHOOSE_RENTAL_ONE_DAYS = [By.XPATH, './/div[text() = "сутки"]']
    BLACK_COLOR_CHECKBOX = [By.ID,'black']
    GRAY_COLOR_CHECKBOX = [By.ID,'grey']
    COMMENT_FIELD = [By. XPATH, './/input[@placeholder = "Комментарий для курьера"]']
    ORDER_BUTTON = [By. XPATH, './/button[contains(@class, "Button_Middle") and text() = "Заказать"]']
    CONFIRM_BUTTON = [By. XPATH, './/button[text() = "Да"]']
    SUCCESSFUL_MESSAGE =[By. XPATH, './/div[text() = "Заказ оформлен"]']
    STATUS_BUTTON = [By. XPATH, './/button[text() = "Посмотреть статус"]']
    

    def __init__(self, driver):
        self.driver = driver
    
    
    @allure.step('Заполни форму заказа')
    def fill_the_form(self, name, last_name, address, metro_st, phone, comment, date, rental, color):
        self.driver.find_element(*self.NAME_FIELD).send_keys(name)
        self.driver.find_element(*self.LAST_NAME_FIELD).send_keys(last_name)
        self.driver.find_element(*self.ADDRESS_FIELD).send_keys(address)
        self.driver.find_element(*self.METRO_FIELD).click()
        self.driver.execute_script("arguments[0].scrollIntoView();",self.driver.find_element(*metro_st))
        self.driver.find_element(*metro_st).click()
        self.driver.find_element(*self.PHONE_NUMBER_FIELD).send_keys(phone)
        self.driver.find_element(*self.NEXT_BUTTON).click()
        self.driver.find_element(*self.DATE_FIELD).click()
        self.driver.find_element(*date).click()
        self.driver.find_element(*self.RENTAL_DROPDOWN).click()
        self.driver.find_element(*rental).click()
        self.driver.find_element(*color).click()
        self.driver.find_element(*self.COMMENT_FIELD).send_keys(comment)
        self.driver.find_element(*self.ORDER_BUTTON).click()

    @allure.step('Подтверди заказ')
    def click_confirm_button(self):
        WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable(self.CONFIRM_BUTTON))
        self.driver.find_element(*self.CONFIRM_BUTTON).click()
    
    @allure.step('Проверь, что появилось сообщение об успешном заказе')  
    def get_successful_message(self):
       return self.driver.find_element(*self.SUCCESSFUL_MESSAGE)
    
    @allure.step('Нажми на кнопку "Статус"') 
    def click_status_button(self):
        self.driver.find_element(*self.STATUS_BUTTON).click()

        
        


       
       


    