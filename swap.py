# Program to swap two numbers entered by the user
num1 = input("Enter the first number: ")
num2 = input("Enter the second number: ")

print(f"\nBefore swapping:\nFirst number = {num1}\nSecond number = {num2}")

num1, num2 = num2, num1

print(f"\nAfter swapping:\nFirst number = {num1}\nSecond number = {num2}")

