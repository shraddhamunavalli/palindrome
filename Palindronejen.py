import sys

# Program to check if a string is a palindrome
if len(sys.argv) == 2:
    text = sys.argv[1]
    print("User provided input:")
else:
    print("No command-line input provided, using manual input:")
    text = input("Enter a string: ")

# Check palindrome
if text == text[::-1]:
    print("It is a palindrome.")
else:
    print("It is not a palindrome.")
