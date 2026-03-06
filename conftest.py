import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options

from curl import MAIN_SITE


@pytest.fixture(scope="function") 
def driver():
    options = Options()
    options.add_argument("--window-size=1920,1080")
    # options.add_argument("--headless")  # для запуска без GUI
    driver = webdriver.Firefox(options=options)
    
    driver.get(MAIN_SITE)
    yield driver
    driver.quit()
