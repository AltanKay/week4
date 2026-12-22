class Rectangle:
    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height

    def area(self) -> int:
        return self.width * self.height

    def perimeter(self) -> int:
        return 2 * (self.width + self.height)


# Örnek kullanım
rect = Rectangle(5, 7)
print("Alan:", rect.area())          # 35
print("Çevre:", rect.perimeter())    # 24