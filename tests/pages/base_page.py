from playwright.sync_api import Page


class BasePage:
    """Базовый класс для всех страниц"""

    def __init__(self, page: Page):
        self.page = page

    def navigate(self, url: str):
        """Переход по URL"""
        self.page.goto(url)

    def get_text(self, selector: str) -> str:
        """Получить текст элемента"""
        return self.page.inner_text(selector)

    def click(self, selector: str):
        """Клик по элементу"""
        self.page.click(selector)

    def fill(self, selector: str, value: str):
        """Заполнить поле"""
        self.page.fill(selector, value)

    def select_option(self, selector: str, value: str):
        """Выбрать опцию в выпадающем списке"""
        self.page.select_option(selector, value)

    def check(self, selector: str):
        """Поставить галочку в чекбоксе"""
        self.page.check(selector)

    def wait_for_selector(self, selector: str, timeout: int = 10000):
        """Ожидание появления элемента"""
        self.page.wait_for_selector(selector, timeout=timeout)

    def wait_for_timeout(self, ms: int):
        """Пауза на указанное количество миллисекунд"""
        self.page.wait_for_timeout(ms)

    def get_alert_text(self) -> str:
        """Получить текст alert (всплывающего окна)"""
        dialog_message = []

        def handle_dialog(dialog):
            dialog_message.append(dialog.message)
            dialog.accept()

        self.page.on("dialog", handle_dialog)
        self.page.wait_for_timeout(500)
        self.page.remove_listener("dialog", handle_dialog)

        return dialog_message[0] if dialog_message else None

    def is_element_visible(self, selector: str) -> bool:
        """Проверить, видим ли элемент"""
        return self.page.is_visible(selector)