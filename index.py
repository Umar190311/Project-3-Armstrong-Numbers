# Python program to check if a number is an Armstrong number

# 1. Get the number from the user
number = input("Enter an integer: ")

# 2. Calculate the number of digits
# The length of the string representation of the number gives the number of digits
num_of_digits = len(number)

# 3. Initialize a variable to store the sum of the powers of the digits
sum_of_powers = 0

# 4. Convert the input string back to an integer for digit processing
original_number = int(number)
temp_number = original_number

# 5. Loop through each digit
# We use a while loop to process the digits from right to left
while temp_number > 0:
    # Get the last digit
    digit = temp_number % 10

    # Raise the digit to the power of the number of digits and add it to the sum
    sum_of_powers += digit ** num_of_digits

    # Remove the last digit (integer division)
    temp_number //= 10

# 6. Check the result
if original_number == sum_of_powers:
    print(f"{original_number} is an Armstrong number.")
else:
    print(f"{original_number} is not an Armstrong number.")