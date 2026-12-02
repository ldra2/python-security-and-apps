"""
Application to manage and display U.S. States information.
This program allows users to display, search, graph, and update state data.
"""
import os
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

# Data Structure: List of dictionaries to store state information.
# Ensure images exist in 'flower_images/' with the exact names below.
us_states = [
    {"name": "California", "capital": "Sacramento", "population": 39538223,
     "flower": "California Poppy", "image": "flower_images/california.jpg"},
    {"name": "Texas", "capital": "Austin", "population": 29145505,
     "flower": "Bluebonnet", "image": "flower_images/texas.jpg"},
    {"name": "Florida", "capital": "Tallahassee", "population": 21538187,
     "flower": "Orange Blossom", "image": "flower_images/florida.jpg"},
    {"name": "New York", "capital": "Albany", "population": 20201249,
     "flower": "Rose", "image": "flower_images/new_york.jpg"},
    {"name": "Pennsylvania", "capital": "Harrisburg", "population": 13002700,
     "flower": "Mountain Laurel", "image": "flower_images/pennsylvania.jpg"}
]

def display_all_states():
    """Sorts and displays all states alphabetically."""
    sorted_states = sorted(us_states, key=lambda x: x["name"])
    print("\n--- U.S. States Information ---")
    for state in sorted_states:
        print(f"State: {state['name']:<15} | Capital: {state['capital']:<12} | "
              f"Population: {state['population']:<10} | Flower: {state['flower']}")

def search_state():
    """Searches for a state and displays its data and flower image."""
    search_name = input("Enter the name of the state to search: ").strip().title()
    found = False

    for state in us_states:
        if state["name"].lower() == search_name.lower():
            print(f"\n--- Found: {state['name']} ---")
            print(f"Capital: {state['capital']}")
            print(f"Population: {state['population']}")
            print(f"Flower: {state['flower']}")

            # Construct absolute path to avoid directory errors
            base_path = os.path.dirname(os.path.abspath(__file__))
            full_path = os.path.join(base_path, state['image'])

            # Attempt to display the image
            if os.path.exists(full_path):
                try:
                    img = mpimg.imread(full_path)
                    plt.imshow(img)
                    plt.axis('off')
                    plt.title(f"{state['flower']} ({state['name']})")
                    plt.show()
                except OSError as error:
                    print(f"Error loading image: {error}")
            else:
                print(f"Error: Image file not found at {full_path}")

            found = True
            break

    if not found:
        print("\nState not found. Please check your spelling and try again.")

def display_top_5_population():
    """Displays a bar graph of the top 5 populated states."""
    sorted_by_pop = sorted(us_states, key=lambda x: x["population"], reverse=True)
    top_5 = sorted_by_pop[:5]

    names = [state["name"] for state in top_5]
    populations = [state["population"] for state in top_5]

    plt.figure(figsize=(10, 6))
    plt.bar(names, populations, color='skyblue')
    plt.xlabel('States')
    plt.ylabel('Overall Population')
    plt.title('Top 5 Populated U.S. States')
    plt.show()

def update_population():
    """Updates the population of a specific state."""
    state_to_update = input("Enter the state name to update its population: ").strip().title()

    for state in us_states:
        if state["name"].lower() == state_to_update.lower():
            while True:
                try:
                    new_pop = int(input(f"Enter the new population for {state['name']}: "))
                    if new_pop < 0:
                        print("Population cannot be negative.")
                        continue
                    state["population"] = new_pop
                    print(f"Success! {state['name']}'s population updated to {new_pop}.")
                    return
                except ValueError:
                    print("Invalid input. Please enter a valid whole number.")
    print("\nState not found. Cannot update population.")

def main():
    """Main menu loop for the application."""
    print("==================================================")
    print("   Welcome to the U.S. States Information System  ")
    print("==================================================")

    while True:
        print("\nMain Menu:")
        print("1. Display all U.S. States (Alphabetical Order)")
        print("2. Search for a specific state and view Flower")
        print("3. View Top 5 Populated States (Bar Graph)")
        print("4. Update a state's population")
        print("5. Exit the program")

        choice = input("\nPlease select an option (1-5): ").strip()

        if choice == '1':
            display_all_states()
        elif choice == '2':
            search_state()
        elif choice == '3':
            display_top_5_population()
        elif choice == '4':
            update_population()
        elif choice == '5':
            print("\nThank you for using the system. Goodbye!")
            break
        else:
            print("\nInvalid selection. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()
