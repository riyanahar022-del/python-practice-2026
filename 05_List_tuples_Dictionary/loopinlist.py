#Directly accesing

fruits = ["apple", "banana", "mango"]

for fruit in fruits:
    print(fruit)



#using index

fruits = ["apple", "banana", "mango"]

for i in range(len(fruits)):
    print(i, fruits[i])


#--------------------

numbers = [10, 20, 30, 40, 50]

total = 0

for num in numbers:
    total += num

print("Total:", total)


#------------------------

numbers = [12, 7, 18, 5, 20, 9, 14, 3]
count=0
for num in numbers:
    if num % 2==0:
        count+=1
print("count of numbers is:",count)

#-------------------------
#find largest
numbers = [23, 56, 12, 89, 34, 67]
largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest number is:", largest)

#------------------------ find smallest
numbers = [45, 12, 78, 5, 34, 21]
smallest = numbers[0]

for num in numbers:
    if num < smallest:
        smallest = num

print("Smallest number is:", smallest)

#---------------------------
numbers = [12, 7, 18, 5, 20, 9, 14, 3]
even=[]
odd=[]

for num in numbers:
    if num % 2==0:
        even.append(num)
    else:
        odd.append(num)

print("Even numbers:", even)
print("Odd numbers:", odd)

