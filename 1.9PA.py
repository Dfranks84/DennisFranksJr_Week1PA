# Dennis Franks Jr
# DENFRA3760
# 1.9 Performance Assessment
# Data Types and Basic Math Operators

# Ask the user for their name and student ID
name = input("Please enter your name: ")
studentID = input("Please enter your Student ID: ")

# Ask the user for two whole numbers
number1 = int(input("Please enter a whole number: "))
number2 = int(input("Please enter a different whole number: "))

# Perform three math calculations
multiplyAnswer = number1 * number2
divideAnswer = number1 / number2
addAnswer = number1 + number2

# Display the results with two decimal places
print(f'The result of {number1} times {number2} is: {multiplyAnswer:.2f}')
print(f'The result of {number1} divided by {number2} is: {divideAnswer:.2f}')
print(f'The result of {number1} plus {number2} is: {addAnswer:.2f}')

# Determine which number is larger
if number1 > number2:
    print("Number 1 is larger than Number 2")

elif number2 > number1:
    print("Number 2 is larger than Number 1")

else:
    print("Both numbers are equal")

# Output the user's name and student ID
print(name)
print(studentID)
