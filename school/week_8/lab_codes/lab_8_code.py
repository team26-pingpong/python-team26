import math

class ShapeManager():
    def create_shape(self, values):
        # self meselesi: bir classa özgü metodları veya variableları getirmeyi
        # değiştirmeyi ve daha bir çok şeyi yapmanı sağlıyor
        if len(values) == 1:
            return Circle(*values)
        elif len(values) == 2:
            return Rectangle(*values)
        elif len(values) == 3:
            return Trapezoid(*values)
        else:
            return 0

    def process(self, command, values):
        if len(values) < 1 or len(values) > 3:
            return 0
        if command == 'A':
            # self=sm idi. şimdi de create_shape içindeki (argüman) self=sm oldu. 
            s = self.create_shape(values)
            return s.area()
        elif command == 'P':
            s = self.create_shape(values)
            return s.perimeter()
        else:
            return 0


class Shape():
        # Normalde bu shape içindekiler hiçbir işe yaramıyor. Ancak kod 
        # karmaşıklaştığında daha sonra bir şekil eklenmek istense, Shape içine 
        # bakılıp "ha demek her shape'in __init__, area() ve perimeter() metodu 
        # olmalı" denir. Ayrıca daha sonrasında isinstance(s, Shape) diyerek bir 
        # nesnenin Shape classından olup olmadığı öğrenilebilir.
    def __init__(self):
        return
    def area(self):
        return
    def perimeter(self):
        return

class Circle(Shape):
    def __init__(self, r):
        # super().method(*args) diyerek mesela Baba sınıf olan 
        # Shape sınıfındaki __init__ metodunu ve argümanlarını da buraya 
        # çocuk sınıf olan circle içine aktarırsın. Daha sonrasında dersin 
        # ki bu metodun içine şu şu parametreleri de ekle diyerek (mesela
        # self.r = r) baba sınıfta olmayan şeyleri de metodun içine eklersin.
        # __init__ dediğimiz metod pythona der ki bu sınıftan bir nesne
        # oluştururken bunları temel olarak yarat ve nesnede tut.
        # manager sınıfta __init__ olmasına gerek yoktur. her sınıfta __init__
        # olmasına da gerek yoktur.
        self.r = r
    def area(self):
        return (3 * self.r * self.r)
    def perimeter(self):
        return 6 * self.r

class Rectangle(Shape):
    def __init__(self, side1, side2):
        self.side1 = side1
        self.side2 = side2
    def area(self):
        return (self.side1 * self.side2)
    def perimeter(self):
        return 2 * (self.side1 + self.side2)

class Trapezoid(Shape):
    def __init__(self, top, bottom, height):
        self.top = top
        self.bottom = bottom
        self.height = height
    def area(self):
        return (self.top + self.bottom) * self.height // 2
    def perimeter(self):
        leg = math.isqrt(self.height ** 2 + (abs(self.bottom - self.top) // 2) ** 2)
        return self.top + self.bottom + 2 * leg

N = int(input())

sm = ShapeManager()

for _ in range(N):
    command, *values = input().split()
    values = list(map(int, values))
    # process içindeki self=sm oldu.
    print(sm.process(command, values))