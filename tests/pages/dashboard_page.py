from pages.base_page import BasePage


class DashboardPage(BasePage):
    """Личный кабинет (страница записи)"""

    def __init__(self, page):
        super().__init__(page)
        self.url = "/dashboard.html"

        # Локаторы
        self.user_info = "#userInfo"  # блок с информацией о пользователе
        self.bookings_list = "#bookingsList"  # список записей
        self.logout_link = "#logoutBtn"  # кнопка выхода

    def open(self, base_url: str):
        """Открыть личный кабинет"""
        self.navigate(base_url + self.url)

    def get_user_info_text(self) -> str:
        """Получить текст с информацией о пользователе"""
        return self.get_text(self.user_info)

    def is_bookings_list_empty(self) -> bool:
        """Проверить, пуст ли список записей"""
        text = self.get_text(self.bookings_list)
        return "У вас пока нет записей" in text

    def logout(self):
        """Выйти из системы"""
        self.click(self.logout_link)
        # Подтверждаем выход в диалоговом окне
        self.page.once("dialog", lambda dialog: dialog.accept())