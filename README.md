cat > README.md << 'EOF'
# Brozers Garage - Детейлинг студия

Проект для автоматизации тестирования веб-приложения.

## Технологии
- Python 3.14
- Playwright
- Pytest
- Allure

## Запуск тестов
```bash
pytest tests/tests/ -v --headed
```
## Allure отчет
```bash
pytest tests/tests/ --alluredir=allure-results -v
allure serve allure-results
```
## Структура

- webapp/ — веб-приложение
- tests/ — автотесты
- test_cases/ — ручные тест-кейсы