"""
Python Voter Registration Application.
This module allows users to register to vote by collecting and validating
their personal information, ensuring they meet the legal requirements.
"""

VALID_STATES = (
    "AL", "AK", "AZ", "AR", "CA", "CO", "CT", "DE", "FL", "GA",
    "HI", "ID", "IL", "IN", "IA", "KS", "KY", "LA", "ME", "MD",
    "MA", "MI", "MN", "MS", "MO", "MT", "NE", "NV", "NH", "NJ",
    "NM", "NY", "NC", "ND", "OH", "OK", "OR", "PA", "RI", "SC",
    "SD", "TN", "TX", "UT", "VT", "VA", "WA", "WV", "WI", "WY"
)

def ask_to_continue():
    """
    Ask the user if they want to continue with the registration process.
    Returns True if the user wants to continue, False otherwise.
    """
    while True:
        response = input("Do you want to continue with Voter Registration? ").strip().lower()
        if response in ['yes', 'y']:
            return True
        if response in ['no', 'n']:
            return False
        print("Invalid input. Please enter Yes or No.")

def get_valid_name(prompt):
    """Prompt the user for a valid name (first or last)."""
    name = ""
    while not name:
        name = input(prompt).strip()
        if not name:
            print("Name cannot be empty. Please try again.")
    return name

def get_valid_age():
    """Prompt for a valid age and check voter eligibility."""
    age = -1
    while age < 0:
        age_input = input("What is your age? ").strip()
        if not age_input.isdigit():
            print("Invalid input. Please enter a numerical value.")
            continue

        age = int(age_input)
        if not 0 <= age <= 120:
            print("Please enter a valid age (between 1 and 120).")
            age = -1

    if age < 18:
        print("You must be at least 18 years old to register. Process terminated.")
        return -1
    return age

def check_citizenship():
    """Prompt for and verify U.S. citizenship status."""
    while True:
        citizen_input = input("Are you a U.S. Citizen? ").strip().lower()
        if citizen_input in ['yes', 'y']:
            return True
        if citizen_input in ['no', 'n']:
            print("You must be a U.S. Citizen to register. Process terminated.")
            return False
        print("Invalid input. Please enter Yes or No.")

def get_valid_state():
    """Prompt for a valid 2-letter U.S. state abbreviation."""
    while True:
        state_input = input("What state do you live? ").strip().upper()
        if state_input in VALID_STATES:
            return state_input
        print("Invalid state. Please enter a valid 2-letter U.S. state.")

def get_valid_zipcode():
    """Prompt for a valid numerical zipcode."""
    while True:
        zip_input = input("What is your zipcode? ").strip()
        if not zip_input:
            print("Zipcode cannot be empty. Please try again.")
        elif not zip_input.isdigit():
            print("Invalid zipcode. Please enter numbers only.")
        else:
            return zip_input

def main():
    """Main entry point for the voter registration application."""
    print("Welcome to the Python Voter Registration Application.")

    success = False
    first_name = last_name = age = state = zipcode = ""

    # Using a single-pass loop to avoid multiple return statements
    while True:
        if not ask_to_continue():
            break

        first_name = get_valid_name("What is your first name? ")
        if not ask_to_continue():
            break

        last_name = get_valid_name("What is your last name? ")
        if not ask_to_continue():
            break

        age = get_valid_age()
        if age == -1:
            break
        if not ask_to_continue():
            break

        if not check_citizenship():
            break
        if not ask_to_continue():
            break

        state = get_valid_state()
        if not ask_to_continue():
            break

        zipcode = get_valid_zipcode()

        success = True
        break

    if success:
        print("\nThanks for registering to vote. Here is the information we received:")
        print(f"Name (first last): {first_name} {last_name}")
        print(f"Age: {age}")
        print("U.S. Citizen: Yes")
        print(f"State: {state}")
        print(f"Zipcode: {zipcode}")
        print("Thanks for trying the Voter Registration Application. "
              "Your voter registration card should be shipped within 3 weeks.")

if __name__ == "__main__":
    main()
    