"""
Math and Security Command Line Application.
This module provides a menu-driven interface to perform various calculations
including password generation, percentages, date differences, and geometry.
"""

import math
import secrets
import string
from datetime import date

def get_valid_float(prompt):
    """Prompt the user for a valid floating-point number."""
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("Invalid input. Please enter a numerical value.")

def get_valid_int(prompt, min_val=None, max_val=None):
    """Prompt the user for a valid integer, optionally with min/max limits."""
    while True:
        try:
            value = int(input(prompt))
            if min_val is not None and value < min_val:
                print(f"Please enter an integer greater than or equal to {min_val}.")
                continue
            if max_val is not None and value > max_val:
                print(f"Please enter an integer less than or equal to {max_val}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")

def ask_yes_no(prompt):
    """Prompt the user for a yes or no question, returning a boolean."""
    while True:
        response = input(prompt).strip().lower()
        if response in ['yes', 'y']:
            return True
        if response in ['no', 'n']:
            return False
        print("Invalid input. Please enter Yes or No.")

def generate_secure_password():
    """Generates a secure password based on user specifications."""
    print("\n--- Generate Secure Password ---")
    length = get_valid_int("Enter the desired length (8 to 128): ", min_val=8, max_val=128)
    use_upper = ask_yes_no("Include uppercase letters? (y/n): ")
    use_lower = ask_yes_no("Include lowercase letters? (y/n): ")
    use_nums = ask_yes_no("Include numbers? (y/n): ")
    use_special = ask_yes_no("Include special characters? (y/n): ")

    character_pool = ""
    if use_upper:
        character_pool += string.ascii_uppercase
    if use_lower:
        character_pool += string.ascii_lowercase
    if use_nums:
        character_pool += string.digits
    if use_special:
        character_pool += string.punctuation

    if not character_pool:
        print("Error: You must select at least one character type.")
        return

    password = ''.join(secrets.choice(character_pool) for _ in range(length))
    print(f"\nGenerated Password: {password}")

def calculate_percentage():
    """Calculates and formats a percentage from a numerator and denominator."""
    print("\n--- Calculate and Format a Percentage ---")
    numerator = get_valid_float("Enter the numerator: ")
    denominator = get_valid_float("Enter the denominator: ")

    if denominator == 0:
        print("Error: Denominator cannot be zero.")
        return

    decimals = get_valid_int("Enter the number of decimal points for formatting: ", min_val=0)

    percentage = (numerator / denominator) * 100
    print(f"\nResult: {percentage:.{decimals}f}%")

def days_until_july_4_2025():
    """Calculates the number of days from today until July 4, 2025."""
    print("\n--- Days until July 4, 2025 ---")
    target_date = date(2025, 7, 4)
    today = date.today()
    delta = target_date - today

    if delta.days > 0:
        print(f"There are {delta.days} days from today until July 4, 2025.")
    elif delta.days == 0:
        print("Today is July 4, 2025!")
    else:
        print(f"July 4, 2025 has passed. It was {abs(delta.days)} days ago.")

def calculate_law_of_cosines():
    """Calculates the missing leg of a triangle using the Law of Cosines."""
    print("\n--- Law of Cosines Calculator ---")
    print("Formula: c^2 = a^2 + b^2 - 2ab * cos(C)")

    side_a = get_valid_float("Enter the length of side a: ")
    side_b = get_valid_float("Enter the length of side b: ")
    angle_c_degrees = get_valid_float("Enter the angle C in degrees: ")

    angle_c_radians = math.radians(angle_c_degrees)

    side_c_squared = (side_a**2) + (side_b**2) - (2 * side_a * side_b * math.cos(angle_c_radians))
    side_c = math.sqrt(side_c_squared)

    print(f"\nThe length of leg c is: {side_c:.2f}")

def calculate_cylinder_volume():
    """Calculates the volume of a Right Circular Cylinder."""
    print("\n--- Volume of a Right Circular Cylinder ---")
    radius = get_valid_float("Enter the radius of the cylinder: ")
    height = get_valid_float("Enter the height of the cylinder: ")

    volume = math.pi * (radius ** 2) * height
    print(f"\nThe volume of the cylinder is: {volume:.2f}")

def display_menu():
    """Displays the main application menu and handles user selection."""
    while True:
        print("\n" + "="*40)
        print("   Math and Security Application Menu")
        print("="*40)
        print("a. Generate Secure Password")
        print("b. Calculate and Format a Percentage")
        print("c. How many days from today until July 4, 2025?")
        print("d. Use the Law of Cosines to calculate the leg of a triangle.")
        print("e. Calculate the volume of a Right Circular Cylinder")
        print("f. Exit program")
        print("="*40)

        choice = input("Please select an option (a-f): ").strip().lower()

        if choice == 'a':
            generate_secure_password()
        elif choice == 'b':
            calculate_percentage()
        elif choice == 'c':
            days_until_july_4_2025()
        elif choice == 'd':
            calculate_law_of_cosines()
        elif choice == 'e':
            calculate_cylinder_volume()
        elif choice == 'f':
            print("\nThank you for visiting the Math and Security application. Goodbye!")
            break
        else:
            print("\nInvalid selection. Please choose a valid option between 'a' and 'f'.")

if __name__ == "__main__":
    display_menu()
    