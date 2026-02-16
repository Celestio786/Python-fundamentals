# Given list
List1 = ['apple', 'banana', 'mango']

# Print each fruit

print("Fruits in the list:")
for fruit in List1:
    print(fruit)

# Find length of each string

print("\nLength of each fruit name:")
for fruit in List1:
    print(fruit, "=", len(fruit))

# Search for a specific string

search_item = input("\nEnter fruit to search: ")

found = False
for fruit in List1:
    if fruit == search_item:
        found = True
        break

if found:
    print(search_item, "is found in the list.")
else:
    print(search_item, "is not found in the list.")

    # Pattern printing using nested for loop

for i in range(1, 6):        
    for j in range(i):       
        print("*", end="")
    print()                 

