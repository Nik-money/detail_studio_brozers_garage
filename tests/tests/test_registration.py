import pytest
import allure
from playwright.sync_api import Page
import sys
import os

# Добавляем путь к папке tests в PYTHONPATH
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.register_page import RegisterPage
from utils.test_data import TestData

@allure.epic("Регистрация пользователя")
@allure.feature("Форма регистрации")
class TestRegistration:
    """Тесты регистрации пользователя"""

    @pytest.fixture(autouse=True)
    def setup(self, page: Page, base_url: str, clear_local_storage):
        """Фикстура, которая выполняется перед каждым тестом"""
        self.page = page
        self.base_url = base_url
        self.register_page = RegisterPage(page)

    @allure.story("Успешная регистрация")
    @allure.title("TC-REG-001: Пользователь может зарегистрироваться с валидными данными")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.tag("smoke", "positive", "registration")
    @allure.link("https://github.com/your-project/test-cases#TC-REG-001", name="Test Case")
    def test_successful_registration(self):
        """
        TC-REG-001: Успешная регистрация с валидными данными
        """
        with allure.step("Открыть страницу регистрации"):
            self.register_page.open(self.base_url)
            allure.attach(
                self.page.screenshot(),
                name="Страница регистрации открыта",
                attachment_type=allure.attachment_type.PNG
            )

        with allure.step("Заполнить форму валидными данными"):
            self.register_page.register(TestData.VALID_USER)
            allure.attach(
                self.page.screenshot(),
                name="Форма заполнена",
                attachment_type=allure.attachment_type.PNG
            )



    @allure.story("Негативные сценарии")
    @allure.title("TC-REG-003: Ошибка при несовпадении паролей")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("negative", "validation", "registration")
    def test_registration_password_mismatch(self):
        with allure.step("Открыть страницу регистрации"):
            self.register_page.open(self.base_url)

        with allure.step("Подготовить данные с разными паролями"):
            user_data = TestData.VALID_USER.copy()
            user_data["confirm_password"] = "WrongPassword123"
            allure.attach(
                str(user_data),
                name="Тестовые данные",
                attachment_type=allure.attachment_type.TEXT
            )

        with allure.step("Заполнить форму и ожидать ошибку"):
            alert_message = self.register_page.register(user_data)

        with allure.step("Проверить сообщение об ошибке"):
            assert alert_message is not None, "Alert не появился"
            assert "не совпадают" in alert_message
            allure.attach(
                alert_message,
                name="Сообщение об ошибке",
                attachment_type=allure.attachment_type.TEXT
            )

        with allure.step("Проверить, что пользователь остался на странице регистрации"):
            assert "register.html" in self.page.url

    @allure.story("UI элементы")
    @allure.title("TC-REG-005: Автоматическое форматирование номера телефона")
    @allure.severity(allure.severity_level.MINOR)
    @allure.tag("ui", "positive", "registration")
    def test_phone_auto_format(self):
        """
        TC-REG-005: Автоформат номера телефона
        """
        with allure.step("Открыть страницу регистрации"):
            self.register_page.open(self.base_url)

        with allure.step("Ввести цифры телефона '9991234567'"):
            formatted_phone = self.register_page.enter_phone("9991234567")
            allure.attach(
                formatted_phone,
                name="Отформатированный телефон",
                attachment_type=allure.attachment_type.TEXT
            )

        with allure.step("Проверить форматирование"):
            expected = "8 (999) 123-45-67"
            assert formatted_phone == expected
