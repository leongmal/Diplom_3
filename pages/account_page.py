from locators.accoutn_locators import AccountLocators
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
import allure

class AccountPage(BasePage):
    @allure.step('Вводим почту')
    def send_email(self, email):
        self.send_keys_to_input(MainPageLocators.EMAIL_FILL, email)

    @allure.step('Вводим пароль')
    def send_password(self, password):
        self.send_keys_to_input(MainPageLocators.PASSWORD_FILL, password)

    @allure.step('Кликаем по кнопке Войти')
    def click_enter_button(self):
        self.click_for_element(AccountLocators.ENTER_BUTTON)

    @allure.step('Получаем URL раздела')
    def get_url_history_orders(self):
        return self.get_url_site()
