text = "programming"
unique_char = ""

for char in text:
    if char not in unique_char:
        unique_char += char

print("Unique characters:", unique_char)