from selenium.webdriver.common.by import By

class MainPageLocators:
    '''Лоркаторы главной страницы'''

    MAIN_PAGE_HEADER = [By.XPATH, '//div[contains(@class, "Header_Logo__23yGT")]']
    "Кнопка 'Заказать' в хэдере"
    ORDER_BUTTON_UP = [By.CLASS_NAME, 'Button_Button__ra12g']
    "Кнопка 'Заказать' в середине страницы"
    ORDER_BUTTON_MIDDLE = [By.XPATH, '//div[contains(@class, "Home_FinishButton")]/button']
    "Раздел 'Вопросы о важном'"
    FAQ_SECTION = [By.XPATH, '//div[contains(@class, "Home_FAQ__3uVm4")]']
    "Вопросы в разделе 'Вопросы о важном'"
    FAQ_ITEMS = {
        1: [By.XPATH, ".//div[@id='accordion__heading-0']"],
        2: [By.XPATH, ".//div[@id='accordion__heading-1']"],
        3: [By.XPATH, ".//div[@id='accordion__heading-2']"],
        4: [By.XPATH, ".//div[@id='accordion__heading-3']"],
        5: [By.XPATH, ".//div[@id='accordion__heading-4']"],
        6: [By.XPATH, ".//div[@id='accordion__heading-5']"],
        7: [By.XPATH, ".//div[@id='accordion__heading-6']"],
        8: [By.XPATH, ".//div[@id='accordion__heading-7']"]
    }
    "Ответы в разделе 'Вопросы о важном'"
    FAQ_ANSWERS_ITEMS = {
        1: [By.XPATH, './/div[@id="accordion__panel-0"]'],
        2: [By.XPATH, './/div[@id="accordion__panel-1"]'],
        3: [By.XPATH, './/div[@id="accordion__panel-2"]'],
        4: [By.XPATH, './/div[@id="accordion__panel-3"]'],
        5: [By.XPATH, './/div[@id="accordion__panel-4"]'],
        6: [By.XPATH, './/div[@id="accordion__panel-5"]'],
        7: [By.XPATH, './/div[@id="accordion__panel-6"]'],
        8: [By.XPATH, './/div[@id="accordion__panel-7"]']
    }
    "Логотип 'Яндекс'"
    HEADER_LOGO_Ya = [By.CLASS_NAME, 'Header_LogoYandex__3TSOI']
    "Логотип 'Самокат'"
    HEADER_LOGO_Scooter = [By.CLASS_NAME, 'Header_LogoScooter__3lsAR']

    PAGE_TITLE = (By.TAG_NAME, 'title')