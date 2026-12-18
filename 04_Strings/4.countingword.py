text = input("Enter a sentence or paragraph: ")

# split() breaks the string into a list of words
words = text.split()
word_count = len(words)

print("Total number of words:", word_count)
