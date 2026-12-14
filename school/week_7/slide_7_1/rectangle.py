class Rectangle:
    def __init__(self, width=1.0, height=1.0):
        if not isinstance(width, (float, int)):
            raise TypeError("Width must be a float or int.")
        if not isinstance(height, (float, int)):
            raise TypeError("Height must be a float or int.")
        if width <= 0 or height <= 0:
            raise ValueError("Width and Height cannot be less or equal to 0.")  
        self.width = width
        self.height = height
    def get_width(self):
        return self.width
    def get_height(self):
        return self.height
    def set_width(self, value):
        if value <= 0:
            raise ValueError("Value cannot be less or equal to 0.")
        if not isinstance(value, (float, int)):
            raise TypeError("Value must be a float or int.")
        self.width = value
    def set_height(self, value):
        if value <= 0:
            raise ValueError("Value cannot be less or equal to 0.")
        if not isinstance(value, (float, int)):
            raise TypeError("Value must be a float or int.")
        self.height = value
    def area(self):
        return self.width * self.height
    def perimeter(self):
        return 2 * (self.width + self.height)
    def __str__(self):
        return f"Width: {self.width}\nHeight: {self.height}"
