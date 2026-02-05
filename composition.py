# Вставьте код из раздела "Композиция и Агрегация"
class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower
    
    def start(self):
        print(f"Двигатель {self.horsepower} л.с. запущен")

class Car:
    def __init__(self, brand, engine_hp):
        self.brand = brand
        self.engine = Engine(engine_hp)  # Композиция
    
    def start(self):
        self.engine.start()
        print(f"{self.brand} готов к движению")

if __name__ == "__main__":
    car = Car("BMW", 300)
    car.start()