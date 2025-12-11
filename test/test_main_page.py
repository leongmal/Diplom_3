import allure
from pages.main_page import ManePage


class TestMainPage:

    @allure.title('Переход по клику на "Конструктор"')
    def test_click_on_designer_transition(self, driver):
        main_page = ManePage(driver)
        main_page.main_page_loading_wait()
        main_page.click_for_personal_account()
        main_page.click_for_designer()
        expected_result = 'Соберите бургер'
        actual_result = main_page.get_text_headline_designer()
        assert actual_result == expected_result
