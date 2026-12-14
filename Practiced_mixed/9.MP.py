#Count uppercase and lowercase letters

text = "PyThOn Programming"

U_c=0
L_c=0

for char in text:
    if char.isupper():
        U_c+=1
    elif char.islower ():
        L_c+=1

print("Uppercase letters:", U_c)
print("Lowercase letters:", L_c)