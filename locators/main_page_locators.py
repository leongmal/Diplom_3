from selenium.webdriver.common.by import By


class MainPageLocators:

    PERSONAL_ACCOUNT_BUTTON = [By.XPATH, '//p[text()="Личный Кабинет"]']
    DESIGNER_BUTTON = [By.XPATH, '//p[text()="Конструктор"]']
    ORDER_FEED_BUTTON = [By.XPATH, '//p[text()="Лента Заказов"]']
    BURGER_INGREDIENT = [By.XPATH, '//img[@alt="Флюоресцентная булка R2-D3"]']
    CLOSE_BURGER_INGREDIENT_CARD = [By.CSS_SELECTOR, '.Modal_modal__close_modified__3V5XS.Modal_modal__close__TnseK']
    COUNTER_INGREDIENT = [By.XPATH, '//a[@href="/ingredient/61c0c5a71d1f82001bdaaa6d"]//p[@class="counter_counter__num__3nue1"]']
 
