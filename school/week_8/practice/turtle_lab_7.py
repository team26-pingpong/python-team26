import turtle

def drawFilledRectangle(t, x, y, w, h, colorP="black", colorF="white"):
	t.penup()
	t.goto(x, y)
	t.pencolor(colorP) 
	t.fillcolor(colorF)
	t.begin_fill()
	t.pendown()
	for i in range(2):
		t.forward(w)
		t.right(90)
		t.forward(h)
		t.right(90)
	t.penup()
	t.end_fill()
	
def drawFlag(t, W, H, N, color1, color2):
	x = -int(W) // 2
	y = int(H) // 2
	for i in range(int(N)):	
		if i % 2 == 0:
			drawFilledRectangle(t, int(x), int(y), int(W), (int(H) // int(N)),"black" , color1)
		elif i % 2 == 1:
			drawFilledRectangle(t, int(x), int(y), int(W), (int(H) // int(N)),"black" , color2)
		y -= (int(H) // int(N))

# main code here
command = input()

t = turtle.Turtle()
W, H, N, color1, color2 = command.split(" ")

drawFlag(t, W, H, N, color1, color2)
	
turtle.done()

