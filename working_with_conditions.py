
"""
Python Conditions Demonstration Script
This script provides a 100% complete blueprint for working with if, elif, else,
logical operators, and truthy/falsy values in Python.
"""

def main():
    print("--- 1. Basic Comparison Operators ---")
    x = 10
    y = 20
    
    if x < y:
        print(f"Comparison True: {x} is strictly less than {y}")
        
    if x != y:
        print(f"Comparison True: {x} is not equal to {y}")


    print("\n--- 2. Multi-branch if-elif-else Chain ---")
    traffic_light = "yellow"
    
    if traffic_light == "red":
        print("Action: Stop completely.")
    elif traffic_light == "yellow":
        print("Action: Slow down and prepare to stop.")
    elif traffic_light == "green":
        print("Action: Go ahead safely.")
    else:
        print("Action: Unknown light signal! Proceed with extreme caution.")


    print("\n--- 3. Combining Conditions (Logical Operators) ---")
    age = 22
    has_id = True
    is_banned = False
    
    # 'and' requires both parts to be True
    # 'not' reverses a Boolean flag
    if age >= 18 and has_id and not is_banned:
        print("Status: Access granted to the venue.")
    else:
        print("Status: Access denied.")

    # 'or' requires only one part to be True
    has_cash = False
    has_card = True
    if has_cash or has_card:
        print("Payment Status: Able to make a purchase.")


    print("\n--- 4. Chained Comparison (Python Shortcut) ---")
    score = 85
    # Checks if score is between 80 and 90 inclusive without needing an 'and' keyword
    if 80 <= score <= 90:
        print(f"Score {score} sits firmly in the B-Grade window.")


    print("\n--- 5. Truthy and Falsy Evaluations ---")
    # Python automatically treats empty containers and None as False
    shopping_cart = []      # Empty list evaluates to Falsy
    user_session = "Active" # Non-empty string evaluates to Truthy
    
    if not shopping_cart:
        print("Cart Notice: Your shopping cart is empty.")
        
    if user_session:
        print(f"Session Notice: User session is status: '{user_session}'")


    print("\n--- 6. Nested Conditions ---")
    is_weekend = True
    weather_sunny = False
    
    if is_weekend:
        if weather_sunny:
            print("Weekend Plan: Go out for a hike!")
        else:
            print("Weekend Plan: Stay indoors and study programming.")
    else:
        print("Weekday Plan: Wake up early and head to work.")


# The standard idiom to ensure the script runs only when executed directly
if __name__ == "__main__":
    main()
