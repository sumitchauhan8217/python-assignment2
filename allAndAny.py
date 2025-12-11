# Check if All Numbers are Positive. Given a list of integers, determine if all numbers are positive. Using all()
# Input : numbers = [1, 2, 3, 4, 5]
#Expected Output : True

numbers = [1, 2, 3, 4, 5]
all_positive = all(num > 0 for num in numbers)
print(all_positive)

# Check if Any Number is Even. Given a list of integers, check if any number is even. Using any()
# Input: numbers = [1, 3, 5, 7, 8]
#Expected Output: True

numbers = [1, 3, 5, 7, 8]
has_even = any(num % 2 == 0 for num in numbers)
print(has_even)

# Determine if any number in a list is divisible by 5 an print.
numbers = [3, 7, 10, 12, 18]
divisible_by_5 = any(num % 5 == 0 for num in numbers)
print(divisible_by_5)


