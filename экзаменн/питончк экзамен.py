import time

class Pizza:
    def __init__(self, name, dough, sauce, toppings, price):
        self.name = name
        self.dough = dough
        self.sauce = sauce
        self.toppings = toppings
        self.price = price

    def prepare(self):
        print(f"\nГотовим пиццу {self.name}:")
        print(f"- Замешиваем {self.dough} тесто...")
        print(f"- Добавляем {self.sauce} соус...")
        print(f"- Выкладываем ингредиенты: {', '.join(self.toppings)}...")

    def bake(self):
        print("- Запекаем при 200°C...")

    def cut(self):
        print("- Нарезаем на ровные кусочки...")

    def pack(self):
        print("- Упаковываем в фирменную коробку. Готово!")


class PepperoniPizza(Pizza):
    def __init__(self):
        super().__init__("Пепперони", "тонкое", "томатный", ["пепперони", "моцарелла"], 500)


class BBQPizza(Pizza):
    def __init__(self):
        super().__init__("Барбекю", "традиционное", "BBQ", ["курица", "бекон", "лук"], 600)


class SeafoodPizza(Pizza):
    def __init__(self):
        super().__init__("Дары Моря", "тонкое", "сливочный", ["креветки", "мидии", "кальмары"], 750)


class Order:
    def __init__(self):
        self.pizzas = []

    def add_pizza(self, pizza):
        self.pizzas.append(pizza)
        print(f"Пицца {pizza.name} добавлена в заказ.")

    def calculate_total(self):
        return sum(p.price for p in self.pizzas)

    def process_order(self):
        for pizza in self.pizzas:
            pizza.prepare()
            pizza.bake()
            pizza.cut()
            pizza.pack()
        print(f"\nЗаказ выполнен! Общая стоимость: {self.calculate_total()} тг .")


class Terminal:
    def __init__(self):
        self.menu = {
            "1": PepperoniPizza,
            "2": BBQPizza,
            "3": SeafoodPizza
        }

    def display_menu(self):
        print("\n--- Меню пиццерии ---")
        print("1. Пепперони - 500 тг.")
        print("2. Барбекю - 600 тг.")
        print("3. Дары Моря - 750тг.")
        print("0. Завершить выбор и оплатить")

    def run(self):
        order = Order()
        while True:
            self.display_menu()
            choice = input("\nВыберите номер пиццы: ")

            if choice == "0":
                if not order.pizzas:
                    print("Вы ничего не выбрали. До встречи!")
                    break

                print(f"Итого к оплате: {order.calculate_total()} руб.")
                confirm = input("Подтверждаете заказ? (да/нет): ").lower()
                if confirm == 'да':
                    order.process_order()
                else:
                    print("Заказ отменен.")
                break

            elif choice in self.menu:
                pizza_class = self.menu[choice]
                order.add_pizza(pizza_class())
            else:
                print("Неверный ввод, попробуйте снова.")


if __name__ == "__main__":
    terminal = Terminal()
    terminal.run()