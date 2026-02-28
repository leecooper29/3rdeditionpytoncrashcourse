from pathlib import Path

path = Path('pi_digits.txt')
contents = path.read_text()
lines = contents.splitlines()

pi_string = '' 
for line in lines:
    pi_string += line.strip()

print(pi_string)
print(len(pi_string))

#--snip--
for line in lines:
    pi_string += line.strip()

birthday = input("Enter your birthday, in the form mmddyy: ")
if birthday in pi_string:
    print("Your birthday appears in the first million digits of pi!")
else:
    print("Your birthday does not appear in the first million digits of pi.")

message = 'enter two numbers and I will add them'
print(message)

"""
Program that adds two numbers with error handling for invalid input.
"""

try:
    first_input = input("Enter the first number: ")
    first_number = int(first_input)
    
    second_input = input("Enter the second number: ")
    second_number = int(second_input)
    
    # Calculate and display result
    result = first_number + second_number
    print(f"\nThe sum of {first_number} and {second_number} is {result}")
    
except ValueError:
    print("\nOops! That's not a valid number.")
    print("Please make sure to enter numeric values only (e.g., 42, -5, 0).")