import allure
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    @allure.step("Подождать загрузки лого с надписью 'Самокат'")
    def wait_visibility_of_scooter_logo(self):
        self.wait_visibility_of_element(MainPageLocators.HEADER_LOGO_Scooter)

    @allure.step("Подождать загрузки лого с надписью 'Яндекс'")
    def wait_visibility_of_yandex_logo(self):
        self.wait_visibility_of_element(MainPageLocators.HEADER_LOGO_Ya)

    @allure.step('Подождать прогрузки отображения заголовка главной страницы')
    def wait_visibility_of_main_page_header(self):
        self.wait_visibility_of_element(MainPageLocators.MAIN_PAGE_HEADER)

    @allure.step('Проверить отображение заголовка главной страницы')
    def check_displaying_of_main_page_header(self):
        return self.check_displaying_of_element(MainPageLocators.MAIN_PAGE_HEADER)

    @allure.step("Кликнуть по кнопке 'Заказать' в хэдере")
    def click_on_order_button_in_header(self):
        self.click_on_element(MainPageLocators.ORDER_BUTTON_HEADER)

    @allure.step("Кликнуть по части лого с надписью 'Самокат' в хэдере")
    def click_on_scooter_logo(self):
        self.click_on_element(MainPageLocators.HEADER_LOGO_Scooter)

    @allure.step("Кликнуть по части лого с надписью 'Яндекс' в хэдере")
    def click_on_yandex_logo(self):
        self.click_on_element(MainPageLocators.HEADER_LOGO_Ya)

    @allure.step("Пролистать до секции 'Вопросы о важном'")
    def scroll_to_faq_section(self):
        self.scroll_to_element(MainPageLocators.FAQ_SECTION)

    @allure.step('Подождать загрузки вопроса в разделе "Вопросы о важнoм"')
    def wait_visibility_of_faq_items(self, data):
        self.wait_visibility_of_element(MainPageLocators.FAQ_QUESTION_ITEMS[data])

    @allure.step("Кликнуть на вопрос в разделе 'Вопросы о важнoм'")
    def click_on_faq_question(self, data):
        self.scroll_to_element(MainPageLocators.FAQ_QUESTION_ITEMS[data])
        self.click_on_element(MainPageLocators.FAQ_QUESTION_ITEMS[data])

    @allure.step('Подождать загрузки ответа в разделе "Вопросы о важнoм"')
    def wait_visibility_of_faq_answer(self, data):
        self.wait_visibility_of_element(MainPageLocators.FAQ_ANSWERS_ITEMS[data])

    @allure.step("Получить текст ответа в разделе 'Вопросы о важнoм'")
    def get_answer_text(self, data):
        return self.get_text_on_element(MainPageLocators.FAQ_ANSWERS_ITEMS[data])

    @allure.step("Получить текст вопроса")
    def get_question_text(self, data):
        return self.get_text_on_element(MainPageLocators.FAQ_QUESTION_ITEMS[data])

    @allure.step("Проверить видимость ответа")
    def is_answer_visible(self, data):
        return self.check_displaying_of_element(MainPageLocators.FAQ_ANSWERS_ITEMS[data])