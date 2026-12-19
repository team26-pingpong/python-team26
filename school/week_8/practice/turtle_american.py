import turtle

t = turtle.Turtle()


def draw_rectangle(x, y, fp, fc, width, height):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.pencolor(fp)
    t.fillcolor(fc)
    t.begin_fill()
    t.setheading(0)
    for _ in range(2):
        t.forward(width)
        t.left(90)
        t.forward(height)
        t.left(90)
    t.end_fill()

def main():
    width = int(input("flag width: "))
    height = width / 1.9

    bg_rectangle_h = height / 13
    start_y = bg_rectangle_h * 6.5
    start_x = x = -width / 2
    y = start_y - bg_rectangle_h
    x = start_x
    for i in range(13):
        fcolor = "red" if i % 2 == 0 else "white"
        draw_rectangle(x, y, "black", fcolor, width, bg_rectangle_h)
        y -= bg_rectangle_h

    union_h = bg_rectangle_h * 7
    union_w = width * 2 / 5
    union_start_y = start_y - union_h

    draw_rectangle(x, union_start_y, "black", "blue", union_w, union_h)

    grid_w = union_w / 13
    grid_h = union_h / 11
    kat_grid = min(grid_w/2, grid_h/2)

    start_x = start_x+grid_w * (3/2)
    start_y = start_y-grid_h * (3/2)

    t.penup()
    t.goto(x, y)
    
    for row in range(9):
        for col in range(11):
            x = start_x + grid_w * col
            y = start_y - grid_h * row
            t.goto(x, y)
            
            if (row + col) % 2 == 0:
                t.pendown()
                t.circle(kat_grid)
                t.penup()
            


        


main()