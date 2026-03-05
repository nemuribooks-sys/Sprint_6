import allure
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators

class OrderPage(BasePage):
    @allure.step("Заполнить первую форму заказа")
    def fill_first_form(self, name, surname, address, metro, phone):
        self.send_keys_to_input(OrderPageLocators.NAME_FIELD, name)
        self.send_keys_to_input(OrderPageLocators.SURNAME_FIELD, surname)
        self.send_keys_to_input(OrderPageLocators.ADDRESS_FIELD, address)
        
        # Клик на поле метро для активации выпадающего списка
        self.click_on_element(OrderPageLocators.METRO_FIELD)
        
        # Выбор станции метро
        metro_locator = OrderPageLocators.metro_statiom(metro)
        self.click_on_element(metro_locator)
        
        self.send_keys_to_input(OrderPageLocators.PHONE_FIELD, phone)
        
    @allure.step("Нажать кнопку 'Далее'")
    def click_next_button(self):
        self.click_on_element(OrderPageLocators.NEXT_BUTTON)

    @allure.step("Заполнить вторую форму заказа")
    def fill_second_form(self, date, rent_days, color, comment):
        # Вводим дату
        date_field = self.wait_for_element_clickable(OrderPageLocators.DATE_FIELD)
        date_field.click()
        date_field.clear()
        date_field.send_keys(date)
        date_field.send_keys(Keys.ENTER)  # Подтверждаем ввод даты
        
        # Кликаем на выпадающий список срока аренды
        self.click_on_element(OrderPageLocators.RENT_DROPDOWN)
        
        # Выбор срока аренды
        rent_option = (OrderPageLocators.RENT_OPTION[0], 
                      OrderPageLocators.RENT_OPTION[1].format(rent_days))
        self.click_on_element(rent_option)
        
        # Выбор цвета
        if color == "black":
            self.click_on_element(OrderPageLocators.COLOR_CHECKBOX_BLACK)
        elif color == "grey":
            self.click_on_element(OrderPageLocators.COLOR_CHECKBOX_GREY)
        
        # Ввод комментария
        self.send_keys_to_input(OrderPageLocators.COMMENT_FIELD, comment)
    
    @allure.step("Нажать кнопку 'Заказать'")
    def click_order_button(self):
        self.click_on_element(OrderPageLocators.ORDER_BUTTON)

    @allure.step("Получить текст всплывающего сообщения")
    def get_order_popup_text(self):
        return self.get_text_on_element(OrderPageLocators.CONFIRM_TEXT)
    
    @allure.step("Подтвердить заказ")
    def confirm_order(self):
        self.click_on_element(OrderPageLocators.CONFIRM_BUTTON)

    @allure.step("Получить текст подтверждающего сообщения")
    def get_number_order_popup_text(self):
        actual_text = self.get_text_on_element(OrderPageLocators.ORDER_TEXT)
        return actual_text
    
    @allure.step("Проверить успешное создание заказа")
    def is_order_successful(self):
        return not self.is_element_not_present(OrderPageLocators.SUCCESS_POPUP)