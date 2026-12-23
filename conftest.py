import pytest
from selenium import webdriver
from config import BASE_URL

@pytest.fixture
def driver():
    browser = webdriver.Edge()
    browser.maximize_window()
    browser.get(BASE_URL)

    yield browser

    browser.quit()