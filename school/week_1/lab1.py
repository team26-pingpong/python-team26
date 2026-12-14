x = int(input())
y = int(input())

tuple1 = (x, y)

print(tuple1)

num1 = tuple1[0]
num2 = tuple1[1]

if num1 > 0 and num2 > 0:
	print("1")
elif num1 < 0 and num2 > 0:
	print("2")
elif num1 < 0 and num2 < 0:
	print("3")
elif num1 > 0 and num2 < 0:
	print("4")
elif num1 == 0 and num2 == 0:
	print("0")
elif num1 == 0 and (num2 < 0 or num2 > 0):
	print("Y")
elif num2 == 0 and (num1 < 0 or num1 > 0):
	print("X")

total = (abs(num1) + abs(num2))

print(total)
