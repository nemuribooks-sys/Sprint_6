import allure
import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import FirstOrder, SecondOrder

class TestOrderFlow:
    @allure.title("Оформление заказа")
    @pytest.mark.parametrize("test_case", [
        {
            "description": "через верхнюю кнопку с первым набором данных",
            "button_type": "top",
            "order": FirstOrder,
            "needs_scroll": False
        },
        {
            "description": "через нижнюю кнопку со вторым набором данных",
            "button_type": "bottom",
            "order": SecondOrder,
            "needs_scroll": True
        }
        ])
    def test_order_creation(self, driver, test_case):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        order = test_case["order"]
        
        # Принять куки
        main_page.accept_cookies()
        
        # Выбор кнопки в зависимости от типа
        if test_case["button_type"] == "bottom":
            main_page.scroll_to_bottom_order_button()
        
        # Нажать соответствующую кнопку
        if test_case["button_type"] == "top":
            main_page.click_on_top_order()
        else:
            main_page.click_on_bottom_order()
        
        # Заполнить первую форму
        order_page.fill_first_form(
            order.name, 
            order.surname, 
            order.address, 
            order.metro, 
            order.phone
        )
        order_page.click_next_button()
        
        # Заполнить вторую форму
        order_page.fill_second_form(
            order.date, 
            order.rent_days, 
            order.color, 
            order.comment
        )
        order_page.click_order_button()
        
        # Проверить текст подтверждения
        confirm_text = order_page.get_order_popup_text()
        confirm_text.strip() == "Хотите оформить заказ?"
       
        # Подтвердить заказ
        order_page.confirm_order()
        order_page.is_order_successful(), "Заказ не был создан успешно"
        
        # Дополнительно проверить текст сообщения
        success_text = order_page.get_number_order_popup_text()
        assert "Заказ оформлен" in success_text, f"Неверный текст подтверждения: {success_text}"