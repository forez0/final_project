# TechStore — фреймворк автоматизованого тестування

Фреймворк для автоматизованого тестування інтернет-магазину [Swag Labs](https://www.saucedemo.com/),
побудований на патерні **Page Object**.

**Стек:** Python 3.10+, Selenium WebDriver, Pytest, Allure, Docker, Jenkins.

## Структура проєкту

```
final_project/
├── pages/                  # Page Objects
│   ├── base_page.py        # BasePage: обгортки над Selenium з явними очікуваннями
│   ├── login_page.py       # Сторінка входу
│   ├── inventory_page.py   # Каталог товарів (додавання в кошик, сортування)
│   ├── cart_page.py        # Кошик
│   └── checkout_page.py    # Оформлення замовлення
├── tests/                  # Тестові сценарії (без локаторів)
│   ├── test_buying_process.py   # E2E: повний цикл покупки
│   ├── test_login.py
│   ├── test_inventory.py
│   └── test_cart.py
├── utils/
│   ├── config.py           # Налаштування (URL, браузер, таймаути, користувачі)
│   └── data_generator.py   # Генерація тестових даних (email, ім'я, індекс)
├── reports/                # Результати Allure (у .gitignore)
├── conftest.py             # Фікстури: запуск і закриття драйвера, скріншот при падінні
├── pytest.ini              # Конфігурація pytest
├── requirements.txt        # Залежності
├── Dockerfile              # Запуск в ізольованому контейнері
├── docker-compose.yml
└── Jenkinsfile             # CI-пайплайн
```

## Тести (10)

| Файл | Тест | Що перевіряє |
|------|------|--------------|
| test_buying_process.py | `test_buy_single_item` | E2E: вхід → «Sauce Labs Backpack» у кошик → Checkout → форма → «Thank you for your order!» |
| test_buying_process.py | `test_buy_multiple_items` | E2E: покупка двох товарів, перевірка суми замовлення |
| test_login.py | `test_successful_login` | Успішний вхід |
| test_login.py | `test_locked_out_user` | Заблокований користувач бачить помилку |
| test_login.py | `test_invalid_password` | Неправильний пароль |
| test_inventory.py | `test_sort_by_price_low_to_high` | Сортування за ціною |
| test_inventory.py | `test_sort_by_name_z_to_a` | Сортування за назвою Z→A |
| test_inventory.py | `test_cart_badge_add_and_remove` | Лічильник кошика при додаванні/видаленні |
| test_cart.py | `test_remove_item_from_cart` | Видалення товару з кошика |
| test_cart.py | `test_checkout_requires_first_name` | Валідація форми доставки |

## Встановлення залежностей

Потрібні Python 3.10+ і Google Chrome. Драйвер браузера Selenium завантажує автоматично (Selenium Manager).

```bash
git clone https://github.com/forez0/final_project.git
cd final_project

python -m venv venv
# Windows:
venv\Scripts\activate
# Linux / macOS:
source venv/bin/activate

pip install -r requirements.txt
```

Для перегляду звіту потрібен **Allure CLI** (а для нього — Java 8+):

- Windows: `scoop install allure`
- macOS: `brew install allure`
- або вручну: <https://allurereport.org/docs/install/>

## Запуск тестів

```bash
pytest                      # усі тести
pytest -m smoke             # лише smoke-тести
pytest -m e2e               # лише наскрізні сценарії
pytest tests/test_buying_process.py
```

Результати Allure автоматично записуються в `reports/allure-results` (налаштовано в `pytest.ini`).

Параметри запуску задаються змінними середовища:

| Змінна | За замовчуванням | Опис |
|--------|------------------|------|
| `BASE_URL` | `https://www.saucedemo.com/` | Адреса сайту |
| `BROWSER` | `chrome` | `chrome` або `firefox` |
| `HEADLESS` | `false` | `true` — без вікна браузера |
| `TIMEOUT` | `10` | Таймаут явних очікувань, с |

Приклад (Linux/macOS): `HEADLESS=true pytest`
Приклад (Windows PowerShell): `$env:HEADLESS="true"; pytest`

## Перегляд звіту Allure

```bash
allure serve reports/allure-results
```

Або згенерувати статичний звіт:

```bash
allure generate reports/allure-results -o reports/allure-report --clean
allure open reports/allure-report
```

## Запуск у Docker

```bash
docker build -t techstore-autotests .
docker run --rm -v "${PWD}/reports:/app/reports" techstore-autotests
allure serve reports/allure-results
```

Або через docker-compose:

```bash
docker compose up --build
```

## Запуск у Jenkins

1. Встановіть у Jenkins плагіни **Pipeline**, **Git**, **Docker Pipeline** та **Allure Jenkins Plugin**.
2. Створіть job типу *Pipeline* → *Pipeline script from SCM* → вкажіть цей репозиторій.
3. Jenkins використає `Jenkinsfile`: збере Docker-образ, запустить тести та опублікує Allure-звіт.

## Архітектурні рішення

- **Page Object:** кожна сторінка — окремий клас, локатори зберігаються в атрибутах класу, тести містять лише виклики методів.
- **BasePage:** `open_url`, `find`, `click`, `get_text` та інші обгортки; усі дії через `WebDriverWait`, `time.sleep()` не використовується.
- **Allure:** методи сторінок позначені `@allure.step` з підписами українською («Користувач натискає кнопку «Увійти»»), тести — `@allure.feature`, `@allure.story`, `@allure.title`, `@allure.severity`. При падінні тесту до звіту автоматично додається скріншот.
- **Ізоляція тестів:** кожен тест отримує новий браузер у режимі інкогніто, тому тести не залежать один від одного й стабільно проходять повторно.
