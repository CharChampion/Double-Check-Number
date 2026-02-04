# Write a Python program to check whether a number entered by the user is greater than 50 or not.
# Also, if it is greater than 50, then check whether it is odd or even.

a = int(input("Enter a number."))

if a > 50:
    if a % 2 == 0:
        print("The number is even.")
    if a % 2 == 1:
        print("The number is odd.")
else:
    pass