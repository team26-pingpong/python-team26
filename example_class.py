def _positive_check(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a number.")
    if value <=0:
        raise ValueError(f'{name} must be greater than 0.')
    return float(value)

class Rectangle:
    def __init__(self, width, height):
        self.height = _positive_check(height, "height")
        self.width = _positive_check(width, "width")
    def area(self):
        return self.width * self.height
    def perimeter(self):
        return 2 * (self.width + self.height)
    def scale(self, factor):
        k = _positive_check(factor, "factor")
        self.width *= k
        self.height *= k
    def __str__(self):
        return f"Rectangle(width={self.width:.2f}, height={self.height:.2f})"

h, w = input().rstrip().split()

rec1= Rectangle(int(h), int(w))
print(rec1.area())
print(rec1.perimeter())
print(rec1)

