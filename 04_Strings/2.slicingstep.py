word = "PYTHON"

print(word[::2])
print(word[1::2])
print(word[::-1])

#-------------------

text = "  hello python  "

print(text.upper())       # HELLO PYTHON
print(text.lower())       # hello python
print(text.strip())       # hello python
print(text.replace("python", "world"))
print(text.startswith("hello"))  # False
print(text.endswith(" "))        # True

#--------------------


text = "python programming"

print(text.upper())
print(text.count("m"))
print(text.find("gram"))
print(text.replace("python", "java"))
print(text.title())