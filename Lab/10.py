#Using map function to square numbers
list_1 = [1,2,3,4,5]
result=list(map(lambda x:x*x,list_1))
print(result)
#Using reduce function for product of numbers
from functools import reduce
numbers = [1, 2, 3, 4, 5]
product = reduce(lambda x, y: x * y, numbers)
print("List of numbers:", numbers)
print("Product of all numbers:", product)
#Using filter() to sort out even numbers
ist_1=[1,2,3,4,5]
result= list(filter(lambda x: x%2==0 ,list_1))
print(result) 