def power(r, n):
    if n == 1:
        return r
    else:   
        return r * power(r, n - 1)

def isPalindrome(word):
    
    word = word.lower()
    
    if len(word) <= 1:
        return True
    
    elif word[0] == word[-1]:
        return isPalindrome(word[1:-1])
    
    else:
        return False
result = isPalindrome("baki")
print(power(3, 5))
print(result)