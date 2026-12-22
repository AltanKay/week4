class Shape:
    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height


class Rectangle(Shape):
    def calculate_area(self) -> float:
        return self.width * self.height


class Square(Shape):
    def __init__(self, side: float):
        # A square has equal width and height
        super().__init__(side, side)

    def calculate_area(self) -> float:
        return self.width * self.height


# Example usage
rect = Rectangle(6, 4)
square = Square(5)

print("Rectangle area:", rect.calculate_area())  # 24
print("Square area:", square.calculate_area())    # 25