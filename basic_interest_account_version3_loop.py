 Basic Interest Calculator - Version 2
start_amount = float(input("Enter the start amount: "))
annual_interest_rate = float(input("Enter the annual interest rate (in %): "))
years = int(input("Enter the number of years: "))

# Calculate total amount using simple interest over multiple years
# Formula: start_amount * (1 + (rate / 100) * years)
total_amount = start_amount * (1 + (annual_interest_rate / 100) * years)
total_interest_received = total_amount - start_amount

# Print the final results (using :.2f to format decimals nicely to 2 places)
print(f"\n--- Savings Summary ({years} Years) ---")
print(f"Total Amount: €{total_amount:.2f}")
print(f"Total Interest Received: €{total_interest_received:.2f}")

# Make sure current_amount exists before using it!
current_amount = start_amount

# Loop through each year
for year in range(1, years + 1):
    interest_earned = current_amount * (annual_interest_rate / 100)
    current_amount += interest_earned
    print(f"Year {year}: Balance = €{current_amount:.2f} (Earned: €{interest_earned:.2f})")
