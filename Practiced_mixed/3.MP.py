
num = 1
count = 0

while num <= 20:
    if num == 15:
        break

    if num % 2 != 0:
        print(num)
        count += 1

    num += 1

print("Total:", count)