import pytest
from playwright.sync_api import BrowserContext, Page
import os
from typing import Generator

# Путь к папке с webapp
WEBAPP_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "webapp")
BASE_URL = f"file://{WEBAPP_PATH}"


@pytest.fixture(scope="function")
def page(context: BrowserContext) -> Generator[Page, None, None]:
    """Создает новую страницу для каждого теста"""
    page = context.new_page()
    yield page
    page.close()


@pytest.fixture(scope="function")
def context(browser) -> Generator[BrowserContext, None, None]:
    """Создает новый контекст браузера"""
    context = browser.new_context()
    yield context
    context.close()


@pytest.fixture(scope="session")
def base_url() -> str:
    """Возвращает базовый URL"""
    return BASE_URL


@pytest.fixture(scope="function")
def clear_local_storage(page: Page) -> Generator[None, None, None]:
    """Очищает localStorage перед тестом"""
    page.add_init_script("""
        localStorage.clear();
        sessionStorage.clear();
    """)
    yield
    try:
        page.evaluate("""
            localStorage.clear();
            sessionStorage.clear();
        """)
    except Exception:
        pass  # Игнорируем ошибку, если страница уже закрыта


@pytest.fixture(scope="function")
def registered_user(page: Page, base_url: str) -> Generator[dict, None, None]:
    """
    Фикстура, которая регистрирует тестового пользователя
    и возвращает его данные
    """
    user_data = {
        "username": "Автотест Пользователь",
        "phone": "8 (999) 123-45-67",
        "car_make": "Kia",
        "car_model": "Rio",
        "car_year": "2023",
        "password": "Test123456"
    }

    page.goto(base_url + "/register.html")

    # Передаем аргументы как один список
    page.evaluate("""
        ([username, phone, carMake, carModel, carYear, password]) => {
            const users = JSON.parse(localStorage.getItem('users') || '[]');
            users.push({
                username: username,
                phone: phone,
                carMake: carMake,
                carModel: carModel,
                carYear: carYear,
                password: password
            });
            localStorage.setItem('users', JSON.stringify(users));
        }
    """, [user_data["username"], user_data["phone"],
          user_data["car_make"], user_data["car_model"],
          user_data["car_year"], user_data["password"]])

    yield user_data

    # Очистка
    page.evaluate("""
        ([phone]) => {
            const users = JSON.parse(localStorage.getItem('users') || '[]');
            const filtered = users.filter(u => u.phone !== phone);
            localStorage.setItem('users', JSON.stringify(filtered));
        }
    """, [user_data["phone"]])