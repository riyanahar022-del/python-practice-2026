#pallindrome string

word = "madam"
original=word

reversed_word = word[::-1]

if original == reversed_word:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")

#---------------------

word = "madam"
reversed_word = ""

for char in word:
    reversed_word = char + reversed_word

if word == reversed_word:
    print("Palindrome")
else:
    print("Not a palindrome")