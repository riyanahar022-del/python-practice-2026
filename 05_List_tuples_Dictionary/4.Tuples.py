#creating a tuple
numbers = (10, 20, 30, 40)
names = ("Riya", "Swati", "Nandini")
mixed = (10, "hello", 3.5, True)

print(numbers)
print(names)
print(mixed)

#---------------------
a = (10,)  # Tuple
b = (10)   # Integer
#------------------------

# numbers = (10, 20, 30)

# numbers[1] = 100
# print(numbers)#error because tuple is immutable

#tuple have 2 methods count and index

print(numbers.count(20))
print(numbers.index(20))