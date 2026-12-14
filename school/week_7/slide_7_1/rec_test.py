import rectangle

def main():
    width = float(input("Width: "))
    height = float(input("Height: "))
    rec_1 = rectangle.Rectangle(width, height)
    print("W:", rec_1.get_width())
    print("H:", rec_1.get_height())
    print("Area:", rec_1.area())
    print("Perimeter:", rec_1.perimeter())
    rec_1.set_width(float(input("Set Width: ")))
    print("W:", rec_1.get_width())
    print("H:", rec_1.get_height())
    print("Area:", rec_1.area())
    print("Perimeter:", rec_1.perimeter())

main()