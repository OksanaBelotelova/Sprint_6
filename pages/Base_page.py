import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:

    ORDER_HEADER_BUTTON = [By. XPATH, './/button[text() = "Заказать"]']
    ORDER_MIDDLE_BUTTON = [By. XPATH,'.//button[contains(@class, "Button_Middle" )]']
    SCOOTER_LOGO = [By. XPATH, './/a[contains(@class, "Header_LogoScooter")]']
    YANDEX_LOGO = [By. XPATH, './/a[contains(@class, "Header_LogoYandex")]']
    DZEN = [By.ID, "LAYOUT_HEADER_APP_CONTAINER_MicroRoot"]

    def __init__(self, driver):
        self.driver = driver
 
    @allure.step('Нажми на кнопку заказать')
    def click_order_button(self, order_button):
        self.find_element(order_button).click()
    
    @allure.step('Проскроль страницу')
    def scroll_to_element(self, element_locator):
        element = self.find_element(element_locator)
        self.execute_script("arguments[0].scrollIntoView();", element)
    
    @allure.step('Нажми на логотип «Самоката»')
    def click_scooter_logo(self):
        self.find_element(self.SCOOTER_LOGO).click()
    
    
    @allure.step('Нажми на логотип «Яндекса»')
    def click_yandex_logo(self):
        self.find_element(self.YANDEX_LOGO).click()
    
    @allure.step('Проверь, что в новом окне через редирект откроется главная страница Дзена')
    def switch_to_second_window(self):
        newWindowHandler = self.driver.window_handles[1]
        self.driver.switch_to.window(newWindowHandler)
        self.wait_until_visible(self.DZEN)

    def wait_until_clickable(self,element, time = 10 ):
        WebDriverWait(self.driver, time).until(expected_conditions.element_to_be_clickable(element))

    def wait_until_visible(self,element, time = 10):
        WebDriverWait(self.driver, time).until(expected_conditions.presence_of_element_located((element)))

    @allure.step('Проверь URL')
    def get_current_page(self):
        return self.driver.current_url
    
    def find_element(self, element):
        return self.driver.find_element(*element)
    
    def execute_script(self, script, element):
        self.driver.execute_script(script, element)