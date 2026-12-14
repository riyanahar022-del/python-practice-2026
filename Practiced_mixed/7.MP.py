text = "PYTHON"
reversed_text = "".join(reversed(text))

print(reversed_text) 



#-------------------

text = "PYTHON"
reversed_text = ""

for char in text:
    reversed_text = char + reversed_text

print(reversed_text)