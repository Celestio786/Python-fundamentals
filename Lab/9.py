my_string = "PYTHON"

# Slicing examples
print("Original string:", my_string)

# 1. Slice from index 0 to 3 (0,1,2)
print("Slice [0:3]:", my_string[0:3])

# 2. Slice from index 2 to end
print("Slice [2:]:", my_string[2:])

# 3. Slice from start to index 4
print("Slice [:4]:", my_string[:4])

# 4. Slice with step (every 2nd character)
print("Slice [::2]:", my_string[::2])

# 5. Reverse the string
print("Reversed string:", my_string[::-1])

# Sample string
text = "  python Programming is Fun  "

print("Original string:", text)

# 1. Convert to uppercase
print("Uppercase:", text.upper())

# 2. Convert to lowercase
print("Lowercase:", text.lower())

# 3. Remove leading and trailing spaces
print("Stripped string:", text.strip())

# 4. Replace a substring
print("Replace 'Fun' with 'Awesome':", text.replace("Fun", "Awesome"))

# 5. Split string into a list
print("Split into words:", text.split())

# 6. Check if string starts with 'python'
print("Starts with 'python':", text.strip().startswith("python"))

# 7. Find index of substring 'Programming'
print("Index of 'Programming':", text.find("Programming"))

# 8. Count occurrence of 'n'
print("Count of 'n':", text.count("n"))
