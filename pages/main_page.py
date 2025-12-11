from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
import allure

class ManePage(BasePage):

    @allure.step('Ждём загрузки главной страницы')
    def main_page_loading_wait(self):
        self.wait_for_element_hide(MainPageLocators.OVERLAY)

    @allure.step('Клик на "Личный кабинет"')
    def click_for_personal_account(self):
        self.click_for_element(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)

    @allure.step('Клик на "Конструктор"')
    def click_for_designer(self):
        self.click_for_element(MainPageLocators.DESIGNER_BUTTON)

    @allure.step('Клик на "Лента заказов"')
    def click_for_orders_feed(self):
        self.click_for_element(MainPageLocators.ORDER_FEED_BUTTON)
