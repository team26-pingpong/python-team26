import turtle

t = turtle.Turtle()
t.hideturtle()
t.color("red", "yellow")
t.begin_fill()
for i in range(2):
    # it starts from (0,0), east(0 degree)
    t.forward(100)
    # rotate 90 degree to left, so to the north
    t.left(90)
    t.forward(150)
    t.left(90)
t.end_fill()