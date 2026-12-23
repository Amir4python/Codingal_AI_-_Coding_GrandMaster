# Armstrong Number Checker
 
# TODO 1: Ask for a number with input() and save it in number.
#         Keep it as text. Do not use int() here.


# TODO 2: Count the digits.
#   2a: Save len(number) in digit_count.
#   2b: Print "Number of digits: " and the count, using an f-string.

 

# TODO 3: Loop through each digit in number.
#   3a: Make power = int(digit) ** digit_count
#   3b: Print "<digit> to the power <digit_count> = <power>"
#   3c: Add power to total using +=


# TODO 4: Show the result.
#   4a: Print "Sum of the powers = <total>"
#   4b: If total equals int(number), print "<number> is an Armstrong number."
#       Otherwise print "<number> is not an Armstrong number."



# Armstrong Number Checker
number = input("Enter a number: ")

digit_count = len(number)
print(f"Number of digits: {digit_count}")

total = 0
for digit in number:
    power = int(digit) ** digit_count
    print(f"{digit} to the power {digit_count} = {power}")
    total += power

print(f"Sum of the powers = {total}")

if total == int(number):
    print(f"{number} is an Armstrong number.")
else:
    print(f"{number} is not an Armstrong number.")
