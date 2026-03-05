import allure
import pytest
from data import FAQ
from pages.main_page import MainPage

@allure.feature("FAQ раздел")
class TestFaqSection:
    @allure.title("Проверка ответов на вопрос")
    @pytest.mark.parametrize('faq_question_button, expected_text', FAQ.FAQ_ANSWERS)
    def test_faq_question(self, driver,faq_question_button, expected_text):
        main_page = MainPage(driver)
        main_page.accept_cookies()
        main_page.scroll_to_faq()
        main_page.click_on_faq_question(faq_question_button)