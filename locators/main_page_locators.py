from selenium.webdriver.common.by import By

class MainPageLocators:
    '''Лоркаторы главной страницы'''

    MAIN_PAGE_HEADER = [By.XPATH, '//div[contains(@class, "Header_Logo__23yGT")]']
    
    "Кнопка 'Заказать' в хэдере"
    ORDER_BUTTON_HEADER = [By.XPATH, ".//div[starts-with(@class, 'Header')]/button[text()='Заказать']"]
    "Кнопка 'Заказать' в середине страницы"
    ORDER_BUTTON_MIDDLE = [By.XPATH, ".//div[starts-with(@class, 'Home')]/button[text()='Заказать']"]

    "Раздел 'Вопросы о важном'"
    FAQ_SECTION = [By.XPATH, '//div[contains(@class, "Home_FAQ__3uVm4")]']
    "Вопросы в разделе 'Вопросы о важном'"
    FAQ_QUESTION_ITEMS = {
        0: [By.ID, "accordion__heading-0"],
        1: [By.ID, "accordion__heading-1"],
        2: [By.ID, "accordion__heading-2"],
        3: [By.ID, "accordion__heading-3"],
        4: [By.ID, "accordion__heading-4"],
        5: [By.ID, "accordion__heading-5"],
        6: [By.ID, "accordion__heading-6"],
        7: [By.ID, "accordion__heading-7"]
    }
    "Ответы в разделе 'Вопросы о важном'"
    FAQ_ANSWERS_ITEMS = {
        0: [By.ID, "accordion__panel-0"],
        1: [By.ID, "accordion__panel-1"],
        2: [By.ID, "accordion__panel-2"],
        3: [By.ID, "accordion__panel-3"],
        4: [By.ID, "accordion__panel-4"],
        5: [By.ID, "accordion__panel-5"],
        6: [By.ID, "accordion__panel-6"],
        7: [By.ID, "accordion__panel-7"]
    }
    "Логотип 'Яндекс'"
    HEADER_LOGO_Ya = [By.CLASS_NAME, 'Header_LogoYandex__3TSOI']
    "Логотип 'Самокат'"
    HEADER_LOGO_Scooter = [By.CLASS_NAME, 'Header_LogoScooter__3lsAR']

    PAGE_TITLE = (By.TAG_NAME, 'title')