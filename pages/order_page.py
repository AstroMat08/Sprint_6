import allure
from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage
from data.data import TestData
from selenium.webdriver.common.keys import Keys


class OrderPage(BasePage):

    @allure.step('Проверить отображение кнопки "Посмотреть статус" после создания заказа')
    def check_displaying_of_button_check_status_of_order(self):
        return self.check_displaying_of_element(OrderPageLocators.button_check_status_of_order)


    @allure.step('Заполнение первой части формы и нажатие кнопки "Далее"')
    def data_entry_first_form(self, test_data):
        self.wait_visibility_of_element(OrderPageLocators.NAME_INPUT)
        self.click_on_element(OrderPageLocators.NAME_INPUT)
        self.send_keys_to_input(OrderPageLocators.NAME_INPUT, test_data[0])
        self.send_keys_to_input(OrderPageLocators.LAST_NAME_INPUT, test_data[1])
        self.send_keys_to_input(OrderPageLocators.ADDRESS_INPUT, test_data[2])
        self.send_keys_to_input(OrderPageLocators.METRO_STATION_INPUT, test_data[3], Keys.DOWN, Keys.ENTER)
        self.send_keys_to_input(OrderPageLocators.PHONE_NUMBER_INPUT, test_data[4])
        self.click_on_element(OrderPageLocators.NEXT_BUTTON)

    @allure.step('Заполнение второй части формы и окно подтверждения')
    def data_entry_second_form(self, test_data):
        self.wait_visibility_of_element(OrderPageLocators.DATE_INPUT)
        self.click_on_element(OrderPageLocators.DATE_INPUT)
        self.send_keys_to_input(OrderPageLocators.DATE_INPUT, test_data[5])
        self.click_on_element(OrderPageLocators.GREY_SCOOTER_CHECKBOX)
        self.click_on_element(OrderPageLocators.RENT_PERIOD_FIELD)
        self.click_on_element(OrderPageLocators.DROPDOWN_RENT_TIME_MENU)
        self.click_on_element(OrderPageLocators.MAKE_ORDER_BUTTON)
        self.wait_visibility_of_element(OrderPageLocators.CONFIRM_ORDER_BUTTON)
        self.click_on_element(OrderPageLocators.CONFIRM_ORDER_BUTTON)