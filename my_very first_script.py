age = 25
print("You said you are " + str(age) + " years old.")

# 1. Get the bill amount
bill = float(input("What is the total bill amount? "))

# 2. Get the tip percentage
percentage = float(input("What percentage tip would you like to leave? "))

# 3. Calculate the tip (no quotes!)
tip = bill * (percentage / 100)

# 4. Print the result
print("Your tip amount is:", tip)

# 5. Calculate the total amount
total_bill = bill + tip

# 6. Print the final summary nicely
print("------------------------")
print("Your bill:", bill)
print("Your tip:", tip)
print("Total to pay:", total_bill)
print("------------------------")
