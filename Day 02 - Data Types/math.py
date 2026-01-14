#Mathematical Operators

print("\n" + "="*50)
print("Addition: " + str(3 + 5))  # Addition
print("Subtraction: " + str(10 - 2))  # Subtraction
print("Multiplication: " + str(4 * 2))  # Multiplication
print("Division: " + str(5 / 3))  # Division (results in float), Implicit type conversion from int to float
print("Floor Division: " + str(5 // 3))  # Floor Division (results in int), Divides and rounds down to nearest whole number
print("Exponentiation: " + str(2 ** 3))  # Exponentiation (2 raised to the POWER of 3)
print("Modulus: " + str(5 % 3))  # Modulus (Remainder after division)
print("\n" + "="*50)
# Order of Operations - PEMDAS (), **, *, /, +, -, Left to Right
print("Order of Operations: " + str(3 * 3 + 3/ 3 - 3))  # Expected output: 7.0
print("Order of Operations with Parentheses: " + str(3 * (3 + 3) / 3 -3))  # Expected output: 3.0

