import playwright, pytest

def test_filter_items(page):
    # Navigate to the inventory page
    page.goto("https://www.saucedemo.com/inventory.html")
"""
    # Select the filter dropdown and choose "Price (low to high)"
    page.locator("data-test=product_sort_container").select_option("lohi")

    # Verify that the items are sorted by price in ascending order
    prices = page.locator(".inventory_item_price").all_text_contents()
    prices = [float(price.replace("$", "")) for price in prices]
    assert prices == sorted(prices), "Items are not sorted by price in ascending order"
    """ 