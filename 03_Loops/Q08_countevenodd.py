numbers = [4, 9, 12, 15, 20, 25]
count_e=0
count_o=0

for num in numbers:
    if num % 2 ==0:
        count_e+=1
    else:
        count_o+=1
print(count_e)
print(count_o)