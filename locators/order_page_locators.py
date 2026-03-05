from selenium.webdriver.common.by import By

class OrderPageLocators:
    # Первая форма
    NAME_FIELD = (By.XPATH, "//input[@placeholder='* Имя']")
    SURNAME_FIELD = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS_FIELD = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_FIELD = (By.XPATH, "//input[@placeholder='* Станция метро']")
    PHONE_FIELD = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")

    # Вторая форма
    DATE_FIELD = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    RENT_DROPDOWN = (By.XPATH, "//div[text()='* Срок аренды']")
    RENT_OPTION = (By.XPATH, "//div[@class='Dropdown-option' and text()='{}']")
    COLOR_CHECKBOX_BLACK = (By.ID, "black")
    COLOR_CHECKBOX_GREY = (By.ID, "grey")
    COMMENT_FIELD = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    ORDER_BUTTON = (By.XPATH, "html/body/div/div/div[2]/div[3]/button[2]")

    # Подтверждение
    CONFIRM_TEXT = (By.XPATH, "//div[contains(text(), 'Хотите оформить заказ?')]")
    CONFIRM_BUTTON = (By.XPATH, "html/body/div/div/div[2]/div[5]/div[2]/button[2]")
    SUCCESS_POPUP = (By.XPATH, "html/body/div/div/div[2]/div[5]/div[1]")
    ORDER_TEXT = (By.XPATH, "//div[contains(text(), 'Заказ оформлен')]")

    @staticmethod
    def metro_statiom(metro):
        return By.XPATH, f"//div[text()='{metro}']"