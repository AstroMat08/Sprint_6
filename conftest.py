import pytest
from selenium import webdriver
from URLs import URLs


@pytest.fixture()
def driver():
    driver = webdriver.Firefox()
    driver.get(URLs.base_url)
    yield driver
    driver.quit()