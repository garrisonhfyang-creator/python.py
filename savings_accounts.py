
# Get inputs from the user
start_amount = float(input("Enter start amount: "))
annual_rate = float(input("Enter annual interest rate (e.g., 5 for 5%): "))
years = int(input("Enter number of years: "))

# Calculate total amount (compounded annually)
total_amount = start_amount * (1 + (annual_rate / 100)) ** years

# Calculate total interest received
total_interest = total_amount - start_amount

# Print results formatted to 2 decimal places
print(f"\n--- Results ---")
print(f"Total amount: ${total_amount:.2f}")
print(f"Total interest received: ${total_interest:.2f}")
