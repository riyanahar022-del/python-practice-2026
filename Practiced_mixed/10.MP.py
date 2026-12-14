text = "Python is very interesting"

result="".join(text.split())
print(result)

#--------------------

text = "Python is very interesting"
result = ""

for char in text:
    if char != " ":
        result += char

print(result)