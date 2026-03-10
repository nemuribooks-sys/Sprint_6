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
    
    @allure.step("Кликнуть на вопрос FAQ")
    def click_on_faq_question(self, question_id):
        faq_locator = MainPageLocators.faq_question_button(question_id)
        self.scroll_to_element(faq_locator)
        self.click_on_element(faq_locator)
    
    @allure.step("Скролл до нижней кнопки 'Заказать'")
    def scroll_to_bottom_order_button(self):
        self.scroll_to_element(MainPageLocators.BOTTOM_ORDER_BUTTON)
    
    @allure.step("Кликнуть на логотип 'Самокат'")
    def click_on_scooter_logo(self):
        self.click_on_element(MainPageLocators.SCOOTER_LOGO)
    
    @allure.step("Кликнуть на логотип 'Яндекс'")
    def click_on_yandex_logo(self):
        self.click_on_element(MainPageLocators.YANDEX_LOGO)

    @allure.step("Подождать кликабельности FAQ раздела")
    def wait_for_faq_clickable(self):
        self.wait_for_element_clickable(MainPageLocators.FAQ_QUESTIONS)

    @allure.step("Получить текст ответа на вопрос")
    def check_faq_answer_text(self, question_id, wait_for_visible=True):
        answer_locator = MainPageLocators.faq_answer_text(question_id)
        if wait_for_visible:
            self.wait_for_element(answer_locator)
            return self.get_text_on_element(answer_locator)
        
    @allure.step("Дождаться изменения URL")
    def wait_for_url_change(self):
        self.driver.switch_to.window(self.driver.window_handles[1])