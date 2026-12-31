char = input("Enter a character: ")

# Using encode() to get the ASCII value
ascii_value = char.encode('ascii')[0]

print(f"The ASCII value of '{char}' is {ascii_value}")