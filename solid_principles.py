# Вставьте код из раздела "Пример с принципами SOLID"
# Принцип единственной ответственности
class Order:
    def __init__(self, items, customer):
        self.items = items
        self.customer = customer
    
    def calculate_total(self):
        return sum(item['price'] * item['quantity'] for item in self.items)

class OrderPrinter:
    def print_receipt(self, order):
        receipt = f"Чек для {order.customer}:\n"
        for item in order.items:
            receipt += f"- {item['name']}: {item['quantity']} x {item['price']} руб.\n"
        receipt += f"Итого: {order.calculate_total()} руб."
        return receipt

if __name__ == "__main__":
    order = Order([
        {'name': 'Книга', 'price': 500, 'quantity': 2}
    ], "Петр Сидоров")
    
    printer = OrderPrinter()
    print(printer.print_receipt(order))