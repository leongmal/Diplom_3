from selenium import webdriver
import pytest
from data import UserMethods, ApiUrl
from helper import DataCreatedUser

@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        driver = webdriver.Chrome()
    else:
        driver = webdriver.Firefox()
    driver.set_window_size(1920, 1080)
    driver.get(ApiUrl.BASE_URL)
    yield driver
    driver.quit()
