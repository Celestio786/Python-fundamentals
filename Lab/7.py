#Hello using a string
print ("hello")
#printing string with a variable
x = "Hi"
print(x)
#printing string with triple quotes
y = '''sadsad'''
print(y)
#Accesing first character using index value
Z = "RADRAD"
ab = Z[0]
print("The first character is:", ab)
#Accessing second character by slicing
my_string = input("Enter a string: ")
sliced_string = my_string[1:]
print("String from the second position onwards:", sliced_string)
#Accessing string up to the fifth character
sliced2 = my_string[:5]
print("String up to the fifth character:", sliced2)
#Access substring from index 1 to 4
substring = my_string[1:4]
print("Substring between index 1 and 4:", substring)
#Reversing the string 
reversed_string = my_string[::-1]
print("Reversed string:", reversed_string)
#only taking alternate character
alternate_chars = my_string[1::2]
print("Every alternate character starting from index 1:", alternate_chars)

