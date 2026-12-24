while True:
    print("-----      My Budget Tracker       -----")
    print("Welcome to your personal budget tracker")
    print("1. Add income")
    print("2. Add expenses")
    print("3. List transactions")
    print("4. Show summary")
    print("0. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Add income selected - coming soon.")

    elif choice == "2":
        print("Add expense selected - coming soon.")

    elif choice == "3":
        print("List transactions selected - coming soon.")

    elif choice == "4":
        print("Show summary selected - coming soon.")

    elif choice == "0":
        print("Thank you for using My Budget Tracker!")
        break

    else:
        print("Invalid choice. Please enter a number between 0 and 4.")
