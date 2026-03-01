import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import allure
from pages.main_page import MainPage

@allure.feature("FAQ раздел")
class TestFaqSection:
    
    @allure.title("Проверка вопроса о стоимости")
    def test_faq_question_0(self, driver):
        main_page = MainPage(driver)
        main_page.accept_cookies()
        main_page.scroll_to_faq()
        main_page.click_on_faq_question(0)
        expected_text = "Сутки — 400 рублей. Оплата курьеру — наличными или картой."
        actual_text = main_page.get_faq_answer_text(0)
        assert actual_text == expected_text
    
    @allure.title("Проверка вопроса о нескольких самокатах")
    def test_faq_question_1(self, driver):
        main_page = MainPage(driver)
        main_page.accept_cookies()
        main_page.scroll_to_faq()
        main_page.click_on_faq_question(1)
        expected_text = "Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим."
        actual_text = main_page.get_faq_answer_text(1)
        assert actual_text == expected_text