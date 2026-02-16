#Skipping banana
List1 = ['apple', 'banana', 'mango']
for fruit in List1:
    if fruit == 'banana':
        continue  
    print(fruit)
#Stopping on banana:)
for fruit in List1:
    if fruit == 'banana':
        break 
    print(fruit)