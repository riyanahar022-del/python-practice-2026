total=0
for i in range(1,21):
    if i % 2 ==0:
        continue
    total+=i
    if i == 13:
        break
print(total)