from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import allure


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)
    
    @allure.step("Пролистать до элемента")
    def scroll_to_element(self, locator):
        element = self.driver.find_element(*locator)
        self.driver.execute_script('arguments[0].scrollIntoView();', element)

    @allure.step("Ожидание загрузки элемента")
    def wait_visibility_of_element(self, locator):
        return WebDriverWait(self.driver, 20).until(expected_conditions.visibility_of_element_located(locator))

    @allure.step("Клик на элемент")
    def click_on_element(self, locator):
        element = self.wait.until(expected_conditions.element_to_be_clickable(locator))
        element.click()

    @allure.step("Найти элемент")
    def find_element(self, locator):
        self.driver.find_element(*locator)

    @allure.step("Ввести значение в поле")
    def send_keys_to_input(self, locator, *keys):
        self.driver.find_element(*locator).send_keys(keys)

    @allure.step("Получить текст элемента")
    def get_text_on_element(self, locator):
        return self.driver.find_element(*locator).text

    @allure.step("Проверить отображается ли элемент")
    def check_displaying_of_element(self, locator):
        return self.driver.find_element(*locator).is_displayed()

    @allure.step('Получить заголовок страницы')
    def get_page_title(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.presence_of_element_located((By.TAG_NAME, 'title')))
        return self.driver.title

    @allure.step('Перейти на другую вкладку')
    def switch_to_next_tab(self):
        self.driver.switch_to.window(self.driver.window_handles[1])