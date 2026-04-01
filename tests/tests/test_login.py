import pytest
import allure
import sys
import os
# Добавляем путь к папке tests в PYTHONPATH
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage


class TestLogin:
    """Тесты авторизации"""

    @pytest.fixture(autouse=True)
    def setup(self, page, base_url, registered_user):
        """
        Фикстура, которая выполняется перед каждым тестом
        registered_user — создает пользователя перед тестом
        """
        self.page = page
        self.base_url = base_url
        self.login_page = LoginPage(page)
        self.dashboard_page = DashboardPage(page)
        self.user_data = registered_user # Данные созданного пользователя

    @allure.story("Успешный вход")
    @allure.title("TC-LOG-001: Пользователь может войти с валидными данными")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.tag("smoke", "positive", "login")
    def test_successful_login(self):
        """TC-LOG-001: Успешный вход с валидными данными"""
        with allure.step("Открыть страницу входа"):
            self.login_page.open(self.base_url)
            allure.attach(
                self.page.screenshot(),
                name="Страница входа",
                attachment_type=allure.attachment_type.PNG
            )
        with allure.step(f"Ввести данные: {self.user_data['phone']} / {self.user_data['password']}"):
            self.login_page.login(
                phone= self.user_data['phone'],
                password=self.user_data['password']
            )
            allure.attach(
                self.page.screenshot(),
                name="Форма входа заполнена",
                attachment_type=allure.attachment_type.PNG
            )
        with allure.step("Проверить переход в личный кабинет"):
            self.page.wait_for_timeout(1000)
            current_url = self.page.url
            allure.attach(
                current_url,
                name="Текущий URL",
                attachment_type=allure.attachment_type.TEXT
            )
            assert self.login_page.is_login_successful(), \
                f'Ожидался dashboard.html, получен {current_url}'

        with allure.step("Проверить отображение информации о пользователе"):
            user_info = self.dashboard_page.get_user_info_text()
            allure.attach(
                user_info,
                name="Информация о пользователе",
                attachment_type=allure.attachment_type.TEXT
            )
            assert self.user_data["username"] in user_info, \
                f"Имя пользователя '{self.user_data['username']}' не найдено в: {user_info}"
            assert self.user_data["phone"] in user_info, \
                f"Телефон '{self.user_data['phone']}' не найден в: {user_info}"

    @allure.story("Вход с неверным паролем")
    @allure.title("TC-LOG-002: Вход с неверным паролем")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.tag("smoke", "negative", "login")
    def test_incorrect_password(self):
        """
        TC-LOG-002: Вход с неверным паролем
        """
        with allure.step("Открыть страницу входа"):
            self.login_page.open(self.base_url)
            allure.attach(
                self.page.screenshot(),
                name="Страница входа открыта",
                attachment_type=allure.attachment_type.PNG
            )

        with allure.step(f"Ввести телефон: {self.user_data['phone']} и неверный пароль: 'wrong_password'"):
            # login() теперь возвращает сообщение из alert
            error_message = self.login_page.login(
                phone=self.user_data["phone"],
                password="wrong_password"
            )
            allure.attach(
                self.page.screenshot(),
                name="Форма входа заполнена (неверный пароль)",
                attachment_type=allure.attachment_type.PNG
            )

        with allure.step("Проверить сообщение об ошибке"):
            allure.attach(
                error_message,
                name="Сообщение об ошибке",
                attachment_type=allure.attachment_type.TEXT
            )
            assert error_message is not None, "Alert не появился"
            assert "Неверный номер телефона или пароль" in error_message, \
                f"Ожидалось 'Неверный номер телефона или пароль', получено: {error_message}"

        with allure.step("Проверить, что остались на странице входа"):
            current_url = self.page.url
            allure.attach(
                current_url,
                name="Текущий URL",
                attachment_type=allure.attachment_type.TEXT
            )
            assert "login.html" in current_url
