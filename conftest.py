import pytest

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

