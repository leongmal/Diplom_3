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

    @allure.step('Клик на "Ингредиент"')
    def click_for_ingredient(self):
        self.click_for_element(MainPageLocators.BURGER_INGREDIENT)

    @allure.step('Клик на крестик в сплывающем окне ингредиента')
    def click_for_close_button_ingredient_card(self):
        self.click_for_element(MainPageLocators.CLOSE_BURGER_INGREDIENT_CARD)

    @allure.step('Кладём ингредиент в корзину')
    def put_ingredient_into_basket(self):
        ingredient = self.wait_for_element(MainPageLocators.BURGER_INGREDIENT)
        basket = self.wait_for_element(MainPageLocators.BASKET)
        self.drag_and_drop_element(ingredient, basket)

    @allure.step('Получаем текст счетчика ингредиента')
    def get_text_counter_ingredient(self):
        return self.get_text_on_element(MainPageLocators.COUNTER_INGREDIENT)

    @allure.step('Клик по кнопке "Оформить заказ"')
    def click_button_arrange_order(self):
        self.click_for_element(MainPageLocators.ARRANGE_ORDER_BUTTON)

    @allure.step('Получаем текст заголовка Конструктора')
    def get_text_headline_designer(self):
        return self.get_text_on_element(MainPageLocators.HEADLINE_ASSEMBLE_BURGER)

    @allure.step('Получаем текст заголовка Лента заказов')
    def get_text_headline_order_feed(self):
        return self.get_text_on_element(MainPageLocators.HEADLINE_ORDER_FEED)

    @allure.step('Получаем текст заголовка окна ингредиента')
    def get_text_headline_details_ingredient(self):
        return self.get_text_on_element(MainPageLocators.HEADLINE_DETAILS_INGREDIENT)
