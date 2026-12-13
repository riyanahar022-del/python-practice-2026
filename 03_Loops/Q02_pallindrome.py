num = 1331
original = num
rev= 0

while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10

if original == rev:
    print("Pallindrome")
else:
    print("Not a pallindrome")