# Вставьте код из раздела "Инкапсуляция"
class BankAccount:
    def __init__(self, account_holder, initial_balance):
        self.account_holder = account_holder
        self.__balance = initial_balance
    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Внесено: {amount} руб.")
        else:
            print("Сумма должна быть положительной")
    
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Снято: {amount} руб.")
        else:
            print("Недостаточно средств или неверная сумма")
    
    def get_balance(self):
        return self.__balance

if __name__ == "__main__":
    account = BankAccount("Иван Иванов", 1000)
    account.deposit(500)
    account.withdraw(200)
    print(f"Баланс: {account.get_balance()} руб.")