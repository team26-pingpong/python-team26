correct = []
wrong = []
different = []

# strings.
secret = input()
guess = input()

found = False

for i in range(len(guess)):
	found = False
	for j in range(len(secret)):
		if guess[i] == secret[j]:
			found = True
			if i == j:
				correct.append(guess[i])
			elif i != j:
				different.append(guess[i])
	if not found:
		wrong.append(guess[i])

print([correct, different, wrong])