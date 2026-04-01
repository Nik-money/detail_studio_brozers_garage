from playwright.sync_api import Page

class LoginPage:
    """Страница входа"""

    def __init__(self, page: Page):
        self.page = page

        # Локаторы элементов
        self.phone_input = "#phone"  # поле телефона
        self.password_input = "#password"  # поле пароля
        self.remember_checkbox = "#remember"  # чекбокс "Запомнить меня"
        self.submit_button = ".btn-submit"  # кнопка "Войти"
        self.register_link = "a[href='register.html']"  # ссылка на регистрацию

    def open(self, base_url: str):
        """Открыть страницу входа"""
        self.page.goto(base_url + "/login.html")

    def login(self, phone: str, password: str, remember: bool = False):
        """
        Выполнить вход

        Returns:
            str: сообщение из alert (если появился), иначе None
        """
        # Заполняем поля
        self.page.fill(self.phone_input, phone)
        self.page.fill(self.password_input, password)

        if remember:
            self.page.check(self.remember_checkbox)

        # Переменная для сообщения
        alert_message = []

        # Обработчик alert
        def handle_dialog(dialog):
            alert_message.append(dialog.message)
            dialog.accept()

        # Регистрируем обработчик ДО нажатия кнопки
        self.page.on("dialog", handle_dialog)

        # Нажимаем кнопку
        self.page.click(self.submit_button)

        # Ждем, чтобы alert появился и обработался
        self.page.wait_for_timeout(2000)

        # Удаляем обработчик
        self.page.remove_listener("dialog", handle_dialog)

        # Возвращаем сообщение
        return alert_message[0] if alert_message else None