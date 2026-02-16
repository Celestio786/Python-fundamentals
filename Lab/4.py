# Greater and Less Than

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

if num1 > num2:
    print(num1, "is greater than", num2)
else:
    print(num1, "is less than or equal to", num2)


# Prime Number Check

number = int(input("\nEnter a number to check prime: "))

if number > 1:
    for i in range(2, number):
        if number % i == 0:
            print(number, "is not a prime number")
            break
    else:
        print(number, "is a prime number")
else:
    print(number, "is not a prime number")


# Grade Calculation

percentage = float(input("\nEnter your percentage: "))

if percentage >= 90:
    print("Grade: A+")
elif percentage >= 80:
    print("Grade: A")
elif percentage >= 70:
    print("Grade: B")
elif percentage >= 55:
    print("Grade: C")
else:
    print("Grade: Fail")

# Blood Donation Eligibility

age = int(input("\nEnter your age: "))
weight = float(input("Enter your weight: "))

if age >= 18:
    if weight >= 50:
        print("You are eligible to donate blood.")
    else:
        print("You are not eligible due to low weight.")
else:
    print("You are not eligible due to age.")
