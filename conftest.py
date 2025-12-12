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

@pytest.fixture
def creating_user():
    user_body = DataCreatedUser.generate_body()
    email = user_body['email']
    password = user_body['password']
    body = UserMethods.creating_user(user_body)
    token = body.json()["accessToken"]
    yield token, email, password
    header = {"Authorization": token}
    UserMethods.delete_user(header)
