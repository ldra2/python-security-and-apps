"""
This module performs phone/zip validation and matrix operations.
"""
import re
import numpy as np

def validate_phone(phone):
    """Validates phone number format."""
    pattern = r'^\d{3}-\d{3}-\d{4}$'
    return re.match(pattern, phone) is not None

def validate_zipcode(zipcode):
    """Validates zip code format."""
    pattern = r'^\d{5}-\d{4}$'
    return re.match(pattern, zipcode) is not None

def get_matrix(name):
    """Prompts user to enter a 3x3 matrix."""
    print(f"\nEnter your {name} 3x3 matrix:")
    matrix_data = []
    for i in range(3):
        row = []
        for j in range(3):
            while True:
                try:
                    val = float(input(f"Row {i+1}, Col {j+1}: "))
                    row.append(val)
                    break
                except ValueError:
                    print("Please enter a valid numeric value.")
        matrix_data.append(row)
    return np.array(matrix_data)

def main():
    """Main function to run the matrix application."""
    while True:
        print("\n***************** Welcome to the Python Matrix Application ***********")
        choice = input("Do you want to play the Matrix Game? Enter Y for Yes or N for No: ")

        if choice.upper() != 'Y':
            print("*********** Thanks for playing Python Numpy ***************")
            break

        while True:
            phone = input("Enter phone number (format XXX-XXX-XXXX): ")
            if validate_phone(phone):
                print("Phone number is valid.")
                break
            print("Invalid format. Please try again.")

        while True:
            zipcode = input("Enter zip code (format XXXXX-XXXX): ")
            if validate_zipcode(zipcode):
                print("Zip code is valid.")
                break
            print("Invalid format. Please try again.")

        matrix1 = get_matrix("first")
        matrix2 = get_matrix("second")

        print("\nYour first 3x3 matrix is:\n", matrix1)
        print("Your second 3x3 matrix is:\n", matrix2)

        print("\nSelect a Matrix Operation from the list below:")
        print("a. Addition\nb. Subtraction\nc. Matrix Multiplication\nd. Element-wise mult.")
        op = input("Selection: ").lower()

        if op == 'a':
            result = matrix1 + matrix2
        elif op == 'b':
            result = matrix1 - matrix2
        elif op == 'c':
            result = np.matmul(matrix1, matrix2)
        elif op == 'd':
            result = np.multiply(matrix1, matrix2)
        else:
            print("Invalid option. Skipping calculations.")
            continue

        print("\nThe results are:\n", result)
        print("The Transpose is:\n", np.transpose(result))
        print("The row mean values:", np.mean(result, axis=1))
        print("The column mean values:", np.mean(result, axis=0))

if __name__ == "__main__":
    main()
    