from playwright.sync_api import Page

class LoginPage:
    """Страница входа"""

    def __init__(self, page: Page):
        self.page = page

        # Локаторы элементов
        self.phone_input = "#phone" # поле телефона
        self.password_input = "#password" # поле пароля
        self.remember_checkbox = "#remember" # чекбокс запомни меня
        self.submit_button = ".btn-submit" # войти
        self.register_link = "a[href='register.html']" # Нет аккаунта? Регистрация


    def open(self, base_url):
        """Открыть страницу входа"""
        self.page.goto(base_url + "/login.html")

    def login(self, phone: str, password: str, remember: bool = False):
        """
        Выполнить вход

        :param phone: "8 (999) 123-45-67"
        :param password: пароль
        :param remember: (True/False)
        """
        # Заполняем поле телефон
        self.page.fill(self.phone_input, phone)

        # Заполняем поле пароль
        self.page.fill(self.password_input, password)

        # Если нужно запомнить пользователя, ставим галочку
        if remember:
            self.page.check(self.remember_checkbox)

        # Нажимаем кнопку входа
        self.page.click(self.submit_button)

    def get_error_message(self) -> str:
        """Получить текст Alert с ошибкой"""
        error_message = []
        def handle_dialog(dialog):
            error_message.append(dialog.message)
            dialog.accept()
        self.page.on("dialog", handle_dialog)
        self.page.wait_for_timeout(500)
        self.page.remove_listener("dialog", handle_dialog)

        return error_message [0] if error_message else None

    def is_login_successful(self) -> bool:
        """Проверить, что после входа перешли в личный кабинет"""
        return "dashboard.html" in self.page.url