from selenium.webdriver.common.by import By

class OrderPageLocators:
    '''Лоркаторы страницы заказа самоката'''

    "Окно 'Для кого самокат'"

    NAME_INPUT = [By.XPATH, "//input[@placeholder='* Имя']"]
    LAST_NAME_INPUT = [By.XPATH, "//input[@placeholder='* Фамилия']"]
    ADDRESS_INPUT = [By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']"]
    METRO_STATION_INPUT = [By.XPATH, "//input[@placeholder='* Станция метро']"]
    SELECT_ITEM_IN_DROPDOWN_LIST = [By.XPATH, ".//li[@class='select-search__row']"]
    PHONE_NUMBER_INPUT = [By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']"]
    NEXT_BUTTON = [By.XPATH, "//button[text()='Далее']"]

    "Окно 'Про аренду'"

    DATE_INPUT = [By.XPATH, "//input[@placeholder='* Когда привезти самокат']"]
    CALENDAR = [By.XPATH, "//div[@class='react-datepicker-popper']"]
    CALENDAR_ITEM = [By.XPATH, "//div[contains(@class, 'react-datepicker') and contains(@tabindex, '0')]"]
    RENT_PERIOD_FIELD = [By.XPATH, "//div[text()='* Срок аренды']"]
    DROPDOWN_RENT_TIME_MENU = [By.XPATH, "//div[@class = 'Dropdown-menu']/div[text() ='сутки']"]
    GREY_SCOOTER_CHECKBOX = [By.XPATH, "//input[@id='grey']"]
    COMMENT_INPUT = [By.XPATH, "//input[@placeholder='Комментарий для курьера']"]
    MAKE_ORDER_BUTTON = [By.XPATH, "//div[contains(@class, 'Order_Buttons')]/button[text()='Заказать']"]

    # Подтверждение заказа
    CONFIRM_ORDER_BUTTON = [By.XPATH, "//button[text()='Да']"]
    CHECK_ORDER_STATUS = [By.XPATH, "//button[text()='Посмотреть статус']"]