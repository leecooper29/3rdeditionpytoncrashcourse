# ordinary numbers
# Store numbers 1 through 9 in a list
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]

# Loop through the list
for number in numbers:
    # Use if-elif-else to determine the proper ordinal ending
    if number == 1:
        print(f"{number}st")
    elif number == 2:
        print(f"{number}nd")
    elif number == 3:
        print(f"{number}rd")
    else:
        print(f"{number}th")
