from selenium.webdriver.common.by import By


class MainPageLocators:
    PERSONAL_ACCOUNT_BUTTON = [By.XPATH, '//p[text()="Личный Кабинет"]']
    DESIGNER_BUTTON = [By.XPATH, '//p[text()="Конструктор"]']
    ORDER_FEED_BUTTON = [By.XPATH, '//p[text()="Лента Заказов"]']
    BURGER_INGREDIENT = [By.XPATH, '//img[@alt="Флюоресцентная булка R2-D3"]']
    CLOSE_BURGER_INGREDIENT_CARD = [By.CSS_SELECTOR, '.Modal_modal__close_modified__3V5XS.Modal_modal__close__TnseK']
    COUNTER_INGREDIENT = [By.XPATH, '//a[@href="/ingredient/61c0c5a71d1f82001bdaaa6d"]//p[@class="counter_counter__num__3nue1"]']
    ARRANGE_ORDER_BUTTON = [By.XPATH,'//button[@class="button_button__33qZ0 button_button_type_primary__1O7Bx button_button_size_large__G21Vg"]']
    BASKET = [By.XPATH, '//div[@class="BurgerConstructor_basket__totalContainer__2Z-ho mr-10"]']
    HEADLINE_ASSEMBLE_BURGER = [By.XPATH, '//h1[text()="Соберите бургер"]']
    HEADLINE_ORDER_FEED = [By.XPATH, '//h1[text()="Лента заказов"]']
    HEADLINE_DETAILS_INGREDIENT = [By.XPATH, '//h2[text()="Детали ингредиента"]']
    EMAIL_FILL = [By.XPATH, '//input[@class="text input__textfield text_type_main-default"]']
    PASSWORD_FILL = [By.XPATH, '//div[@class="input pr-6 pl-6 input_type_password input_size_default"]/input[@class="text input__textfield text_type_main-default"]']
    OVERLAY = [By.XPATH, './/div[contains(@class, "Modal_modal_overlay__x2ZCr")]/parent::div']
