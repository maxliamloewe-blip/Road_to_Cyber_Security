word = "Holo"
print(word.find("o"))
print(word.rfind("o"))
print("Hello".find("E"))

# .find() & .rfind() give you the index of a specific character ( Line 2 & 3 ).

# Indexes are a number road for each place holder, they start at 0 

# For example "H" in word is index 0 ( Line 1 ).

# While .find() gives you the first occurence of a character, .rfind() gives you the last ( Line 2 & 3 ).

# If a character was'nt found, both give -1
