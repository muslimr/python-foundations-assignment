# Function to reverse a string
def reverse_string(text):
    # The slicing method [::-1] reverses the string
    # It starts from the end and moves backwards
    reversed_text = text[::-1]

    # Return the reversed result
    return reversed_text


# Ask the user to input a string
user_input = input("Enter a string: ")

# Call the function and store result
result = reverse_string(user_input)

# Display the reversed string
print("Reversed string:", result)