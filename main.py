"""
=========================================
Eolas Engineering Toolkit
Developed by Eolas Dynamics

Author: James McG
Version: 0.1
=========================================
"""

def display_menu():
    print("\n=========================================")
    print("      EOLAS ENGINEERING TOOLKIT")
    print("=========================================")
    print("1. Unit Converter")
    print("2. Power Calculator")
    print("3. Energy Calculator")
    print("4. Exit")


def main():

    while True:

        display_menu()

        choice = input("\nSelect an option: ")

        if choice == "1":
            print("\nUnit Converter coming soon...")

        elif choice == "2":
            print("\nPower Calculator coming soon...")

        elif choice == "3":
            print("\nEnergy Calculator coming soon...")

        elif choice == "4":
            print("\nThank you for using the Eolas Engineering Toolkit.")
            break

        else:
            print("\nInvalid option. Please try again.")


if __name__ == "__main__":
    main()