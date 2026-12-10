# 1 Number Guessing Game
import random

# Generate random number between 1 and 10
secret_number = random.randint(1, 10)

# Set maximum attempts
attempts = 3

while attempts > 0:

    guess = int(input("Guess the number (between 1 and 10): "))

    # Check if the guess is out of range
    if guess < 1 or guess > 10:
        print("Your guess is out of range. Please guess a number between 1 and 10.")
        continue

    # Check if the guess is lower than the secret number
    elif guess < secret_number:
        print("Too low. Try again.")

    # Check if the guess is greater than the secret number
    elif guess > secret_number:
        print("Too high. Try again.")

    # If the guess is correct
    else:
        print("Congratulations! You guessed the correct number.")
        break

    attempts -= 1

else:
    print("Better luck next time!")
    print("The correct number was:", secret_number)



# 2 Multiplication Table Generator

    # Prompt user for input
number = int(input("Enter the number for which you want the multiplication table: "))

# Generate multiplication table
for i in range(1, 11):
    result = number * i
    print(number, "x", i, "=", result)

# 3 BMI Calculator

    # Define a function to calculate BMI
def calculate_bmi(weight, height):
    bmi = weight / (height ** 2)
    return bmi

# Get input from the user
weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))

# Call the function
result = calculate_bmi(weight, height)

# Display the BMI
print("Your BMI is:", round(result, 2))