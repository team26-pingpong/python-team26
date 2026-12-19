import turtle


def draw_star(t, size=150, color="gold", fill=True):
    """Draw a 5-point star using a Turtle instance."""
    t.pencolor(color)
    if fill:
        t.fillcolor(color)
        t.begin_fill()

    for _ in range(5):
        t.forward(size)
        t.right(144)  # Exterior turn angle for a 5-point star

    if fill:
        t.end_fill()


screen = turtle.Screen()
screen.bgcolor("midnightblue")

pen = turtle.Turtle()
pen.speed(0)  # Fastest animation
pen.penup()
pen.goto(-75, 25)
pen.pendown()

draw_star(pen, size=150, color="gold", fill=True)
pen.hideturtle()

turtle.done()