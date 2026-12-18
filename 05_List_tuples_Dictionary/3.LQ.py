a=[10,20,30]
b=a
b.append(40)
print(a)
print(b)#does not create new list 

#Copy

a=[10,20,30]
b=a.copy()
b.append(40)

print(a)
print(b)

#new trick to copy list 
a = [10, 20, 30]

# Create an independent copy
b = a[:]

# Modify b
b.append(40)
b[0] = 100

print("Original list:", a)
print("Copied list:", b)