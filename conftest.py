import pytest

from pathlib import Path
from playwright.sync_api import expect

from pages.login_page import LoginPage
from pages.cart_page import CartPage
from pages.product_page import ProductPage
from pages.inventory_page import InventoryPage
from pages.checkOut_page import CheckOutPage

@pytest.fixture
def login_page(page):
    return LoginPage(page)

@pytest.fixture
def inventory_page(page):
    return InventoryPage(page)

@pytest.fixture
def cart_page(page):
    return CartPage(page)

@pytest.fixture
def checkout_page(page):
    return CheckOutPage(page)

@pytest.fixture
def product_page(page):
    return ProductPage(page)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    # Capture screenshot when the test execution fails
    if report.when == "call" and report.failed:

        page = item.funcargs.get("page")

        if page is not None:
            screenshot_dir = Path("screenshots")
            screenshot_dir.mkdir(exist_ok=True)

            test_name = (
                item.nodeid
                .replace("/", "_")
                .replace("\\", "_")
                .replace("::", "_")
            )

            screenshot_path = screenshot_dir / f"{test_name}.png"

            try:
                page.screenshot(
                    path=str(screenshot_path),
                    full_page=True
                )
                print(f"\nScreenshot saved: {screenshot_path}")

            except Exception as error:
                print(f"\nScreenshot capture failed: {error}")
