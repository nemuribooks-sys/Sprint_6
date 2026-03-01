import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators

class MainPage(BasePage):
    @allure.step("Кликнуть на кнопку 'Заказать' вверху страницы")
    def click_on_top_order(self):
        self.click_on_element(MainPageLocators.TOP_ORDER_BUTTON)

    @allure.step("Кликнуть на кнопку 'Заказать' внизу страницы")
    def click_on_bottom_order(self):
        self.click_on_element(MainPageLocators.BOTTOM_ORDER_BUTTON)

    @allure.step("Принять куки")
    def accept_cookies(self):
        self.click_on_element(MainPageLocators.COOKIE_ACCEPT_BUTTON)

    @allure.step("Скролл до FAQ раздела")
    def scroll_to_faq(self):
        self.scroll_to_element(MainPageLocators.FAQ_QUESTIONS)
    
    @allure.step("Кликнуть на вопрос FAQ с индексом {index}")
    def click_on_faq_question(self, index):
        locator = (MainPageLocators.FAQ_QUESTION_BUTTON[0], 
                  MainPageLocators.FAQ_QUESTION_BUTTON[1].format(index))
        self.scroll_to_element(locator)
        self.click_on_element(locator)
    
    @allure.step("Получить текст ответа на вопрос с индексом {index}")
    def get_faq_answer_text(self, index):
        locator = (MainPageLocators.FAQ_ANSWER_TEXT[0], 
                  MainPageLocators.FAQ_ANSWER_TEXT[1].format(index))
        return self.get_text_on_element(locator)
    
    @allure.step("Скролл до нижней кнопки 'Заказать'")
    def scroll_to_bottom_order_button(self):
        self.scroll_to_element(MainPageLocators.BOTTOM_ORDER_BUTTON)
    
    @allure.step("Кликнуть на логотип 'Самокат'")
    def click_on_scooter_logo(self):
        self.click_on_element(MainPageLocators.SCOOTER_LOGO)
    
    @allure.step("Кликнуть на логотип 'Яндекс'")
    def click_on_yandex_logo(self):
        self.click_on_element(MainPageLocators.YANDEX_LOGO)
