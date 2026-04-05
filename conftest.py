import os
import pytest
import urllib.parse
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selene import Browser, Config
from dotenv import load_dotenv
from utils import attach

# 1. Константа по умолчанию
DEFAULT_BROWSER_VERSION = "128.0"

# 2. Функция регистрации параметров (ОБЯЗАТЕЛЬНО должна быть здесь)
def pytest_addoption(parser):
    parser.addoption(
        '--browser_version',
        default=DEFAULT_BROWSER_VERSION
    )

# Загружаем .env один раз при импорте
load_dotenv(override=True)

@pytest.fixture(scope='function')
def setup_browser(request):
    # Получаем версию браузера из параметров pytest
    browser_version = request.config.getoption('--browser_version')

    # Читаем логин и пароль из .env и удаляем лишние пробелы по краям
    login = os.getenv('LOGIN', '').strip()
    password = os.getenv('PASSWORD', '').strip()

    if not login or not password:
        pytest.fail(f"Ошибка: LOGIN или PASSWORD не найдены в .env файле. Проверьте путь к файлу и его содержимое.")

    # Экранируем логин и пароль на случай спецсимволов (@, # и т.д.)
    safe_login = urllib.parse.quote_plus(login)
    safe_password = urllib.parse.quote_plus(password)

    options = Options()
    selenoid_capabilities = {
        "browserName": "chrome",
        "browserVersion": browser_version,
        "selenoid:options": {
            "enableVNC": True,
            "enableVideo": True
        }
    }
    options.capabilities.update(selenoid_capabilities)

    # ... ваш код выше ...
    executor = f"https://{safe_login}:{safe_password}@selenoid.autotests.cloud/wd/hub"

    # ДОБАВЬТЕ ЭТО:
    print(f"\nПОЛНЫЙ URL ДЛЯ ПОДКЛЮЧЕНИЯ: https://{safe_login}:******@selenoid.autotests.cloud/wd/hub")
    print(f"ЛОГИН ИЗ .ENV: '{login}'")
    print(f"ПАРОЛЬ ИЗ .ENV: '{password}'")

    driver = webdriver.Remote(
        command_executor=executor,
        options=options
    )

    driver = webdriver.Remote(
        command_executor=executor,
        options=options
    )

    browser = Browser(Config(driver))

    yield browser

    # Добавляем аттачменты (скриншоты, логи, видео)
    attach.add_html(browser)
    attach.add_screenshot(browser)
    attach.add_logs(browser)
    attach.add_video(browser)

    browser.quit()