from pages.order_page import OrderPage

def test_successful_order(order_page):
    order_page.open()
    order_page.order_scooter()
    order_page.should_show_success()

def test_empty_required_field(order_page):
    order_page.open()
    order_page.click_next()
    order_page.should_show_required_errors()

def test_invalid_phone_format(order_page):
    order_page.open()
    order_page.fill_first_step(phone="+79998887766я")
    order_page.click_next()
    order_page.should_show_phone_error()