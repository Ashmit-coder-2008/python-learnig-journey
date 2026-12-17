# Project Duplicate Remover

# Step 1: Create a list
number = [10,20,10,30,40,20,50,30]

# Step 2: Print original list
print("Original List: ",number)

# Step 3: Remove duplicates
unique_number = list(dict.fromkeys(number))

# Step 4: Print unique numbers
print("Uniquenumber: ", unique_number)

# step 5: Create a string
word = "programning"

# step 6: print original string
print("original word: ", word)

# step 7: Remove deplicate characters
unique_word = "".join(dict.fromkeys(word))

# step 8: print unique characters
print("unique characters: ",unique_word)