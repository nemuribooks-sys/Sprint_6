import sys
import os
import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options

# Добавляем корневую директорию в путь поиска модулей
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

@pytest.fixture(params=["firefox"]) 
def driver(request):
    if request.param == "firefox":
        options = Options()
        options.add_argument("--window-size=1920,1080")
        # options.add_argument("--headless")  # для запуска без GUI
        driver = webdriver.Firefox(options=options)
    
    driver.get("https://qa-scooter.praktikum-services.ru/")
    yield driver
    driver.quit()