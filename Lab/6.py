def first_10_even():
    for i in range(1, 11):
        print(i*2)

print("First 10 even numbers:")
first_10_even()

#Custom iterator

mytuple = (1, 2, 3)
myit = iter(mytuple)

print(next(myit))
print(next(myit))
print(next(myit))