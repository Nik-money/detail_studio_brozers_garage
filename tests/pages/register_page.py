from playwright.sync_api import Page


class RegisterPage:
    """Страница Регистрации"""

    def __init__(self, page: Page):
        self.page = page

        # Локаторы элементов
        self.username_input = '#username'
        self.phone_input = '#phone'
        self.car_make_select = '#car_make'
        self.car_model_select = '#car_model'
        self.car_year_select = '#car_year'
        self.password_input = '#password'
        self.confirm_password_input = '#confirm_password'
        self.agreement_checkbox = '#agreement'
        self.submit_button = '.btn-submit'

    def open(self, base_url: str):
        """Открыть страницу регистрации"""
        self.page.goto(base_url + '/register.html')

    def register(self, user_data: dict, expect_error: bool = False):
        """
        Заполнить форму регистрации
        user_data = {
            'username': 'Имя',
            'phone': '8 (999) 123-45-67',
            'car_make': 'Kia',
            'car_model': 'Rio',
            'car_year': '2023',
            'password': 'Test123456'
        }
        """
        # Ждем, пока форма загрузится
        self.page.wait_for_selector(self.username_input, timeout=5000)
        # Заполняем имя
        self.page.fill(self.username_input, user_data['username'])

        # Заполняем телефон
        self.page.fill(self.phone_input, user_data['phone'])

        # Выбираем марку автомобиля
        self.page.select_option(self.car_make_select, user_data['car_make'])

        # Ждем, пока загрузятся модели
        self.page.wait_for_timeout(500)

        # Выбираем модель
        self.page.select_option(self.car_model_select, user_data['car_model'])

        # Выбираем год
        self.page.select_option(self.car_year_select, user_data['car_year'])

        # Заполняем пароль
        self.page.fill(self.password_input, user_data['password'])

        # Заполняем подтверждение
        if 'confirm_password' in user_data:
            confirm_pwd = user_data['confirm_password']
        else:
            confirm_pwd = user_data['password']

        self.page.fill(self.confirm_password_input, confirm_pwd)

        # Ставим галочку
        self.page.check(self.agreement_checkbox)

        # Переменная для сообщения из alert
        alert_message = []

        def handle_dialog(dialog):
            alert_message.append(dialog.message)
            dialog.accept()

        # Регистрируем обработчик
        self.page.on("dialog", handle_dialog)

        # Нажимаем кнопку
        self.page.click(self.submit_button)

        # Ждем 2 секунды, чтобы код JavaScript выполнился и alert появился
        self.page.wait_for_timeout(2000)

        # Удаляем обработчик
        self.page.remove_listener("dialog", handle_dialog)

        # Возвращаем сообщение
        return alert_message[0] if alert_message else None

    def is_registration_successful(self) -> bool:
        """Проверить, что после регистрации перешли в личный кабинет"""
        return "dashboard.html" in self.page.url

    def get_error_message(self) -> str:
        """
        Получить текст alert с ошибкой
        Когда появляется alert (всплывающее окно), Playwright его перехватывает
        """
        dialog_message = None
        def handle_dialog(dialog):
            nonlocal dialog_message
            dialog_message = dialog.message # сохраняем текст сообщения
            dialog.accept() # нажимаем ок (или закрыть)

            self.page.once("dialog", handle_dialog) # ждем появления alert
            return dialog_message  # возвращаем текст

    def enter_phone(self, phone_digits: str):
        """
        Ввести цифры телефона и вернуть отформатированное значение
        phone_digits: строка с цифрами (например, 9991234567)
        """
        # Очищаем поле телефона (на случай, если там что-то было)
        self.page.fill(self.phone_input, "")
        # Вводим цифры
        self.page.fill(self.phone_input, phone_digits)
        # Ждем немного, чтобы форматирование успело сработать
        self.page.wait_for_timeout(500)
        # Возвращаем текущее значение поля
        return self.page.input_value(self.phone_input)
