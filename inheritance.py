# Вставьте код из раздела "Наследование"
class Vehicle:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
    
    def get_info(self):
        return f"{self.brand} {self.model} ({self.year})"

class Car(Vehicle):
    def __init__(self, brand, model, year, fuel_type):
        super().__init__(brand, model, year)
        self.fuel_type = fuel_type
    
    def honk(self):
        print("Би-бип!")
    
    def get_info(self):
        base_info = super().get_info()
        return f"{base_info}, Тип топлива: {self.fuel_type}"

if __name__ == "__main__":
    car = Car("Toyota", "Camry", 2022, "Бензин")
    print(car.get_info())
    car.honk()