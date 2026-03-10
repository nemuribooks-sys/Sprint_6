from selenium.webdriver.common.by import By

class MainPageLocators:
    # Кнопки заказа
    TOP_ORDER_BUTTON = (By.XPATH, "//button[@class='Button_Button__ra12g' and contains(text(), 'Заказать')]")
    BOTTOM_ORDER_BUTTON = (By.XPATH, "//button[text()='Заказать']")

    # Логотипы
    SCOOTER_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoScooter__')]")
    YANDEX_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoYandex__')]")
    DZEN = (By.XPATH, "//*[@id='dzen-header']")

    # Куки 
    COOKIE_ACCEPT_BUTTON = (By.ID, "rcc-confirm-button")

    # FAQ раздел
    FAQ_QUESTIONS = (By.XPATH, "//div[text()='Вопросы о важном']")

    @staticmethod
    def faq_question_button(question_id):
        return By.XPATH, f"//div[@id='accordion__heading-{question_id}']"
    
    @staticmethod
    def faq_answer_text(question_id): 
        return By.XPATH, f"//div[@id='accordion__panel-{question_id}']"