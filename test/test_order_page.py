import pytest
from helper import CreatedOrder
from pages.order_page import OrderFeedPage
from pages.main_page import ManePage
from pages.account_page import AccountPage
import allure


class TestOrderFeedPage:
    @allure.title('При создании нового заказа счётчик "Выполнено за всё время" увеличивается')
    def test_create_new_order_counter_increases(self, driver, creating_user):
        main_page = ManePage(driver)
        account_page = AccountPage(driver)
        order_page = OrderFeedPage(driver)
        main_page.main_page_loading_wait()
        token, email, password = creating_user
        main_page.click_for_personal_account()
        account_page.send_email(email)
        account_page.send_password(password)
        account_page.click_enter_button()
        main_page.main_page_loading_wait()
        main_page.click_for_orders_feed()
        number_orders = order_page.get_data_counter_orders_for_all_time()
        CreatedOrder.created_order(token)
        expected_result = str(int(number_orders) + 1)
        actual_result = order_page.get_data_counter_orders_for_all_time()
        assert actual_result == expected_result

    @allure.title('При создании нового заказа счётчик "Выполнено за сегодня" увеличивается')
    def test_create_order_today_counter_increases(self, driver, creating_user):
        main_page = ManePage(driver)
        account_page = AccountPage(driver)
        order_page = OrderFeedPage(driver)
        main_page.main_page_loading_wait()
        token, email, password = creating_user
        main_page.click_for_personal_account()
        account_page.send_email(email)
        account_page.send_password(password)
        account_page.click_enter_button()
        main_page.main_page_loading_wait()
        main_page.click_for_orders_feed()
        number_orders = order_page.get_data_counter_for_today()
        CreatedOrder.created_order(token)
        expected_result = str(int(number_orders) + 1)
        actual_result = order_page.get_data_counter_for_today()
        assert actual_result == expected_result

    @allure.title('При создании заказа он появляется в разделе "В работе"')
    def test_create_order_appears_in_section(self, driver, creating_user):
        main_page = ManePage(driver)
        account_page = AccountPage(driver)
        order_page = OrderFeedPage(driver)
        main_page.main_page_loading_wait()
        token, email, password = creating_user
        main_page.click_for_personal_account()
        account_page.send_email(email)
        account_page.send_password(password)
        account_page.click_enter_button()
        main_page.main_page_loading_wait()
        main_page.click_for_orders_feed()
        order_page.get_data_counter_orders_for_all_time()
        number = CreatedOrder.created_order(token)
        actual_result = order_page.get_data_section_in_progress(number)
        expected_result = f'0{number}'
        assert actual_result == expected_result
