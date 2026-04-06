# Function to find the largest number in a list
def find_largest(numbers):
    # Assume the first number is the largest
    largest = numbers[0]

    # Loop through each number in the list
    for num in numbers:
        # Compare current number with the largest
        if num > largest:
            # Update largest if current number is bigger
            largest = num

    # Return the largest value found
    return largest


# Example list of numbers
numbers_list = [12, 45, 7, 89, 23, 56]

# Call the function
largest_number = find_largest(numbers_list)

# Display the result
print("Largest number:", largest_number)