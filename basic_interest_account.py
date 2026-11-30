# 1. First, define your variables by asking for user input
start_amount = float(input("enter the amount: "))
interest_rate = float(input("enter the final amount (in %) : "))

# 2. Now that interest_rate exists, Python can use it here!
interest_received = start_amount * (interest_rate / 100)
total_amount = start_amount + interest_received

# 3. Print out your results
print(f"Interest Received: {interest_received}")
print(f"Total Amount: {total_amount}")
