import allure
import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import FirstOrder, SecondOrder

class TestOrderFlow:
    @allure.title("Оформление заказа через верхнюю кнопку 'Заказать'")
    @pytest.mark.parametrize("order_data", [
        (FirstOrder, "верхнюю"),
        (SecondOrder, "верхнюю")
        ])
    def test_order_through_top_button(self, driver, order_data):
        order, button_position = order_data
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        
        # Принять куки
        main_page.accept_cookies()
        
        # Нажать на верхнюю кнопку "Заказать"
        main_page.click_on_top_order()
        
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
        assert confirm_text.strip() == "Хотите оформить заказ?"
       
        # Подтвердить заказ
        order_page.confirm_order()
    
    @allure.title("Оформление заказа через нижнюю кнопку 'Заказать'")
    @pytest.mark.parametrize("order_data", [
        (FirstOrder, "нижнюю"),
        (SecondOrder, "нижнюю")
        ])
    def test_order_through_bottom_button(self, driver, order_data):
        order, button_position = order_data
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        
        # Принять куки
        main_page.accept_cookies()
        
        # Скролл до нижней кнопки и клик
        main_page.scroll_to_bottom_order_button()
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
        assert confirm_text.strip() == "Хотите оформить заказ?"
        
        # Подтвердить заказ
        order_page.confirm_order()