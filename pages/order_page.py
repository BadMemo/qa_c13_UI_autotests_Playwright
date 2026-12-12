from playwright.sync_api import Page, expect

class OrderPage:
    def __init__(self, page: Page):
        self.page = page
        self.base_url = "https://qa-scooter.praktikum-services.ru"

    def open(self):
        self.page.goto(self.base_url + "/order")

    # --- первая форма ---
    def fill_first_step(self, name: str = "Иван", surname: str = "Иванов",
                        address: str = "Иваново 27", phone: str = "+79998887766"):
        self.page.get_by_role("textbox", name="* Имя").fill(name)
        self.page.get_by_role("textbox", name="* Фамилия").fill(surname)
        self.page.get_by_role("textbox", name="* Адрес: куда привезти заказ").fill(address)
        self.page.get_by_role("textbox", name="* Станция метро").click()
        self.page.get_by_role("button", name="Лубянка").click()
        self.page.get_by_role("textbox", name="* Телефон: на него позвонит курьер").fill(phone)

    def click_next(self):
        self.page.get_by_role("button", name="Далее").click()

    # --- вторая форма ---
    def fill_second_step(self):
        self.page.get_by_role("textbox", name="* Когда привезти самокат").click()
        self.page.get_by_text("27").click()
        self.page.get_by_text("* Срок аренды").click()
        self.page.get_by_text("сутки").click()
        self.page.get_by_role("button", name="Заказать").last.click()
        self.page.get_by_text("Да", exact=True).click()

    def order_scooter(self):
        self.fill_first_step()
        self.click_next()
        self.fill_second_step()

    # --- проверки ---
    def should_show_success(self):
        expect(self.page.get_by_text("Заказ оформлен")).to_be_visible()

    def should_show_required_errors(self):
        expect(self.page.get_by_text("Введите корректное имя")).to_be_visible()
        expect(self.page.get_by_text("Введите корректную фамилию")).to_be_visible()
        expect(self.page.get_by_text("Выберите станцию")).to_be_visible()
        expect(self.page.get_by_text("Введите корректный номер")).to_be_visible()

    def should_show_phone_error(self):
        expect(self.page.get_by_text("Введите корректный номер")).to_be_visible()