import turtle 

def drawSquare(t, x, y, s, colorF="Black"): 
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor(colorF)
    t.begin_fill()
    for i in range(4):
        t.forward(s)
        t.left(90)
    t.end_fill()
    

def drawBoard(t, R, C, S, color1, color2): 
    y = ((R * S) // 2) - S
    for i in range(R):
        x = -((C * S) // 2)
        for j in range(C):
            if (i + j) % 2 == 0:
                drawSquare(t, x, y, S, color1)
            else:
                drawSquare(t, x, y, S, color2)
            x += S
        y -= S

R, C, S, color1, color2 = input().split()
R = int(R)
C = int(C)
S = int(S)
t = turtle.Turtle()
t.speed(0)
drawBoard(t, R, C, S, color1, color2)

turtle.done() 