numb1 = int(input())
list1 = []
while numb1 > 0:
	numb1 % 10
	numb1 //= 10

list1.reverse() 
print(list1)

i = len(list1)
j = 0
flag = False

while i > 0:
	if list1[i-1] != list1[j]:
		flag = True
	i -= 1
	j += 1
	
if flag == True:
	print(0)
else:
	print(1)
