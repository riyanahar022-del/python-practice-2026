a = 0
b = 1
n = 7
count= 0
while count < n:
    print(a, end=" ")
    a, b = b, a + b
    count += 1