import os
import pytest
from playwright.sync_api import Browser, Page
from pages.order_page import OrderPage

@pytest.fixture()
def page(browser, request):
    page = browser.new_page()

    yield page

    # TODO: если тест завершился с ошибкой, сохранить скриншот
    # Подсказка: используйте request.node.rep_call.failed
    # Скриншоты сохраняйте в папку screenshots/

    page.close()


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)

    if rep.when == "call" and rep.failed:
        os.makedirs("screenshots", exist_ok=True)
        page = item.funcargs.get("page")
        if page:
            page.screenshot(path=f"screenshots/{item.name}.png") 

@pytest.fixture(scope="session")
def browser(playwright):
    return playwright.firefox.launch(headless=False)

# page — фикстура pytest-playwright
@pytest.fixture
def order_page(page):
    return OrderPage(page)