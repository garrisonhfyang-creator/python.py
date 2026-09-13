def main():
    print("=== Mobile Python App Initialized ===")
    
    # Get user input (works in mobile terminal emulators)
    user_name = input("Enter your name: ")
    print(f"Hello, {user_name}! Welcome to your mobile app.")
    
    # Example logic loop
    while True:
        print("\n[1] Check Status\n[2] Exit")
        choice = input("Select an option: ")
        
        if choice == '1':
            print("Status: Everything is running smoothly on your device!")
        elif choice == '2':
            print("Exiting app. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
