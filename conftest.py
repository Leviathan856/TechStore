"""Pytest fixtures and configuration."""

import os
import allure
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service


@pytest.fixture(scope="function")
def driver():
    """Фікстура ініціалізації та завершення роботи WebDriver."""
    chrome_options = Options()

    headless_env = os.environ.get("HEADLESS", "0").strip().lower()
    if headless_env in ("1", "true", "yes"):
        chrome_options.add_argument("--headless=new")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--window-size=1920,1080")

    chrome_options.add_argument("--disable-search-engine-choice-screen")
    chrome_options.add_argument(
        "--disable-features=PasswordGeneration,PasswordManagerUI"
    )
    chrome_options.add_argument("--disable-save-password-bubble")

    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.default_content_setting_values.notifications": 2,
    }
    chrome_options.add_experimental_option("prefs", prefs)
    chrome_options.add_experimental_option(
        "excludeSwitches", ["enable-automation"]
    )
    chrome_options.add_experimental_option("useAutomationExtension", False)

    chrome_bin = os.environ.get("CHROME_BIN")
    chromedriver_path = os.environ.get("CHROMEDRIVER_PATH")

    if chrome_bin:
        chrome_options.binary_location = chrome_bin

    if chromedriver_path:
        service = Service(executable_path=chromedriver_path)
    else:
        from webdriver_manager.chrome import ChromeDriverManager

        service = Service(ChromeDriverManager().install())

    web_driver = webdriver.Chrome(service=service, options=chrome_options)

    if headless_env not in ("1", "true", "yes"):
        web_driver.maximize_window()

    yield web_driver

    web_driver.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Хук для створення скріншота в Allure при падінні автотесту."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        web_driver = item.funcargs.get("driver")
        if web_driver:
            try:
                screenshot = web_driver.get_screenshot_as_png()
                allure.attach(
                    screenshot,
                    name="screenshot_on_failure",
                    attachment_type=allure.attachment_type.PNG,
                )
            except Exception as exc:
                print(f"[WARN] Не вдалося зберегти скріншот в Allure: {exc}")
