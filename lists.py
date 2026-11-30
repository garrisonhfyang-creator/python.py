# --- Calculating the Average of a List using a For Loop ---

# 1. Create a list of numbers (e.g., student test scores)
scores = [85, 90, 78, 92, 88]

total_sum = 0
count = 0

# 2. Iterate through each number in the list using a for loop
for score in scores:
    total_sum += score  # Add the current score to our running total
    count += 1          # Count how many scores there are

# 3. Calculate the final average
average = total_sum / count

# 4. Print the results cleanly
print("--- Score Summary ---")
print(f"Scores list: {scores}")
print(f"Total sum of scores: {total_sum}")
print(f"Number of scores: {count}")
print(f"Average score: {average:.2f}")
