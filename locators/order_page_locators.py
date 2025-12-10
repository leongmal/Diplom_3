from selenium.webdriver.common.by import By


class OrderFeedPageLocators:

    NUMBER_ORDER_CARD = [By.XPATH, '//li[@class="OrderHistory_listItem__2x95r mb-6"]//p[@class="text text_type_digits-default"]']
    COUNTER_ORDERS_FOR_ALL_TIME = [By.XPATH, '//div[@class="undefined mb-15"]/p[@class="OrderFeed_number__2MbrQ text text_type_digits-large"]']
    
