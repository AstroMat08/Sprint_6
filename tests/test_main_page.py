import allure
from pages.main_page import MainPage
from conftest import driver
from data.data import TestData
import pytest


class TestMainPageFaq:
    @allure.title('Проверка раздела "Вопросы о важном"')
    @allure.description('Проверка появления нужного текста при нажатии на каждый вопрос в разделе')
    #@pytest.mark.parametrize('question_number, expected_answer', TestData.test_expected_answer_faq)
    #def test_click_faq_expand_icons_text_is_expected(self, driver, question_number, expected_answer):
    #    main_page = MainPage(driver)
    #    main_page.scroll_to_faq_section()
    #    main_page.wait_visibility_of_faq_items(question_number)
    #    main_page.click_on_faq_items(question_number)
    #    main_page.wait_visibility_of_faq_items(question_number)
    #    actual_answer = MainPage.get_displayed_text_from_faq_answer(data=question_number)
    #    assert actual_answer == expected_answer

    @pytest.mark.parametrize('index', [0, 1, 2, 3, 4, 5, 6, 7])
    def test_click_answers_true(self, driver, index):
    
        main_page = MainPage(driver)
        
        main_page.scroll_to_faq_section()

        main_page.wait_visibility_of_faq_items(index)
        
        main_page.click_on_faq_question(index)

        main_page.wait_visibility_of_faq_items(index)

        question = main_page.get_question_text(index)
        answer = main_page.get_answer_text(index)
        
        # Ожидаемые данные из тестовых данных
        _, expected_answer = TestData.test_expected_answer_faq[index]
        
        assert answer == expected_answer, \
            f"Ответ {index}: ожидался '{expected_answer}', но получен '{answer}'"