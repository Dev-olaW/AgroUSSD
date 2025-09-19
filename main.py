from users import Farmer  # Import the Farmer class
from storage import load_farmers, save_farmers  # For saving/loading data

# Function to register a new farmer
def register_farmer():
    print("\nFARMER REGISTRATION")
    name = input("Enter your full name: ")
    phone = input("Enter your phone number: ")
    location = input("Enter your farm location: ")
    farm_size = input("Enter your farm size (in hectares): ")
    crops = input("Enter your main crops (separate by comma): ")
    pin = input("Set a 4-digit PIN: ")

 # Create a new Farmer object
    farmer = Farmer(name, phone, location, farm_size, crops, pin)

    # Load existing farmers from file
    farmers = load_farmers()

      # Add the new farmer to the list
    farmers.append(farmer.to_dict())

    # Save the updated list back to file
    save_farmers(farmers)
    print("Registration successful!")


    # Function to login a farmer
def login_farmer():
    print("\nFarmer Login ")
    phone = input("Enter your phone number: ")
    pin = input("Enter your PIN: ")

    farmers = load_farmers()

    for data in farmers:
        if data['phone'] == phone and data['pin'] == pin:
            print(f"\nWelcome to AgroUSSD, {data['name']}!")
            return Farmer.from_dict(data)
        
    print("Invalid phone number or PIN")
    return None


# Main menu function
def main_menu():
    while True:
        print("\nAgroUSSD Main Menu")
        print("1. Register as Farmer")
        print("2. Login as Farmer")
        print("3. Exit")

        choice = input("Enter your choice(1/2/3): ")

        if choice == "1":
            register_farmer()
        elif choice == "2":
            farmer = login_farmer()
            if farmer:
                farmer_menu(farmer)
        elif choice == "3":
            print("Exiting. Goodbye")
            break
        else:
            print("Invalid choice. Please try again.")


    #The Farmer menu after login.
def farmer_menu(farmer):
    print("\nFarmer Menu")
    print("1. View Profile")
    print("2. Logout")

    choice = input("Enter your choice(1/2): ")
    if choice == "1":
        print(f"\nName:{farmer.name}")
        print(f"Phone: {farmer.phone}")
        print(f"Location: {farmer.location}")
        print(f"Farm Size: {farmer.farm_size}")
        print(f"Crops: {farmer.crops}")
    elif choice == "2":
            print("Logging out")

if __name__ == "__main__":
    main_menu()       