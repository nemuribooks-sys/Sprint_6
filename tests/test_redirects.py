import allure
from pages.main_page import MainPage
from pages.base_page import BasePage
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@allure.feature("Навигация по логотипам")
@allure.story("Проверка перехода по логотипам Самоката и Яндекса")

class TestLogoNavigation:
    
    @allure.title("Проверка перехода на главную страницу при клике на логотип 'Самокат'")
    @allure.description("При клике на логотип Самоката происходит переход на главную страницу сервиса")
    def test_scooter_logo_navigation(self, driver):
        main_page = MainPage(driver)
        base_page = BasePage(driver)
        
        # Принять куки
        main_page.accept_cookies()
        
        # Перейти на страницу заказа
        main_page.click_on_top_order()
        
        # Проверить, что мы на странице заказа
        assert "order" in base_page.url, "Не удалось перейти на страницу заказа"
        
        # Кликнуть на логотип Самоката
        main_page.click_on_scooter_logo()
        
        # Проверить, что произошел переход на главную страницу
        assert base_page.url == "https://qa-scooter.praktikum-services.ru/", "Не удалось перейти на главную страницу"
    
    @allure.title("Проверка открытия Дзена при клике на логотип Яндекса")
    @allure.description("При клике на логотип Яндекса открывается новая вкладка с главной страницей Дзена")
    def test_yandex_logo_navigation(self, driver):
        main_page = MainPage(driver)
        
        # Принять куки
        main_page.accept_cookies()
        
        # Кликнуть на логотип Яндекса
        main_page.click_on_yandex_logo()
        
        # Переключиться на новую вкладку
        driver.switch_to.window(driver.window_handles[1])
        
        # Подождать загрузки страницы
        WebDriverWait(driver, 10).until(
            EC.url_contains("dzen.ru")
            )
        
        # Проверить URL
        current_url = driver.current_url
        assert "dzen.ru" in current_url or "yandex.ru" in current_url, \
            f"Ожидался переход на Дзен, получен URL: {current_url}"
        
        # Закрыть вкладку и вернуться на исходную
        driver.close()
        driver.switch_to.window(driver.window_handles[0])