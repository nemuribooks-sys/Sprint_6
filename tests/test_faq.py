import allure
import pytest
import time
from data import FAQ
from pages.main_page import MainPage

@allure.feature("FAQ раздел")
class TestFaqSection:
    @allure.title("Проверка ответов на вопрос")
    @pytest.mark.parametrize('faq_question_button, expected_text', FAQ.FAQ_ANSWERS)
    def test_faq_question(self, driver, faq_question_button, expected_text):
        main_page = MainPage(driver)
        main_page.accept_cookies()
        main_page.scroll_to_faq()
        main_page.wait_for_faq_clickable()
        main_page.click_on_faq_question(faq_question_button)
        time.sleep(1)  # Пауза после клика для открытия ответа
        
        # Получаем фактический текст ответа
        actual_text = main_page.check_faq_answer_text(faq_question_button)
        
        # Очищаем текст от лишних пробелов и точки в конце
        actual_clean = " ".join(actual_text.split()).rstrip('.')
        expected_clean = " ".join(expected_text.split()).rstrip('.')
        
        assert actual_clean == expected_clean, \
            f"Ответ на вопрос {faq_question_button} не соответствует ожидаемому\n" \
            f"Ожидалось: {expected_clean}\n" \
            f"Получено: {actual_clean}"