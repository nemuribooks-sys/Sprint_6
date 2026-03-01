import allure
from pages.main_page import MainPage
from pages.order_page import OrderPage

@allure.feature("Оформление заказа")
@allure.story("Позитивный сценарий заказа самоката")
class TestOrderFlow:
    
    @allure.title("Оформление заказа через верхнюю кнопку 'Заказать'")
    @allure.description("Проверка полного флоу заказа самоката с первым набором данных")
    def test_order_through_top_button_first_set(self, driver):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        
        # Принять куки
        main_page.accept_cookies()
        
        # Нажать на верхнюю кнопку "Заказать"
        main_page.click_on_top_order()
        
        # Заполнить первую форму
        order_page.fill_first_form(
            name="Мария",
            surname="Егоренкова",
            address="Москва, ул. Ленина, 1",
            metro="Сокольники",
            phone="+79995554466"
            )
        order_page.click_next_button()
        
        # Заполнить вторую форму
        order_page.fill_second_form(
            date="03.04.2026",
            rent_days="сутки",
            color="black",
            comment="Позвонить за час до доставки"
        )
        order_page.click_order_button()
        order_page.confirm_order()
        
        # Проверить успешное создание заказа
        assert order_page.is_order_successful(), "Заказ не был создан успешно"
    
    @allure.title("Оформление заказа через нижнюю кнопку 'Заказать'")
    @allure.description("Проверка полного флоу заказа самоката со вторым набором данных")
    def test_order_through_bottom_button_second_set(self, driver):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        
        # Принять куки
        main_page.accept_cookies()
        
        # Нажать на нижнюю кнопку "Заказать" (предварительно проскроллить до неё)
        main_page.scroll_to_bottom_order_button()
        main_page.click_on_bottom_order()
        
        # Заполнить первую форму
        order_page.fill_first_form(
            name="Олег",
            surname="Егоренков",
            address="Москва, пр-т Мира, 10, кв 25",
            metro="ВДНХ",
            phone="+79876543210"
            )
        order_page.click_next_button()
        
        # Заполнить вторую форму
        order_page.fill_second_form(
            date="26.12.2024",
            rent_days="двое суток",
            color="grey",
            comment="Оставить у двери"
        )
        order_page.click_order_button()
        order_page.confirm_order()
        
        # Проверить успешное создание заказа
        assert order_page.is_order_successful(), "Заказ не был создан успешно"