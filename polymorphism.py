# Вставьте код из раздела "Полиморфизм"
from math import pi

class Shape:
    def area(self):
        raise NotImplementedError("Метод area должен быть переопределен")

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return pi * self.radius ** 2

if __name__ == "__main__":
    shapes = [Rectangle(4, 5), Circle(3)]
    for shape in shapes:
        print(f"Площадь: {shape.area():.2f}")