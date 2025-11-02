## Дипломный проект. Часть 3: UI-тестирование Stellar Burgers
<hr>

## Студентка: Татьяна Павлова, 28 когорта

Тестируем веб-приложение Stellar Burgers. Тесты покрывают основные пользовательские сценарии:
- навигацию между основными разделами сайта;
- взаимодействие с ингредиентами и оформлением заказа;
- обновление информации в ленте заказов после создания нового заказа.
Тесты выполняются в браузерах Google Chrome и Mozilla Firefox.

## Стек
- Python 3.10+  
- Selenium WebDriver
- Pytest  
- Allure для отчётов  

## Структура проекта
- 'pages/' — Page Object для страниц приложения
- 'locators.py' — локаторы элементов интерфейса
- 'tests/' — тесты
- 'data.py' — константы
- 'conftest.py' — фикстуры
- 'allure-results/' — результы для генерации отчёта

## Создание и активация виртуального окружения
```bash
python -m venv venv
source venv/bin/activate   # для Linux/Mac
venv\Scripts\activate      # для Windows
```

## Запуск тестов
1. Установить зависимости:
```bash
pip install -r requirements.txt
```

2. Запустить тесты:
```bash
pytest --alluredir=allure_results
```

3. Сгенерировать Allure-отчёт:
```bash
allure serve allure_results
```
