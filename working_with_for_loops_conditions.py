
Python Loops and Conditions Script
Demonstrates filtering, breaking, continuing, and aggregating data using loops.
"""

def main():
    # Test dataset: Products with prices and stock quantities
    inventory = [
        {"name": "Laptop", "price": 1200, "stock": 5},
        {"name": "Mouse", "price": 25, "stock": 0},
        {"name": "Monitor", "price": 300, "stock": 12},
        {"name": "HDMI Cable", "price": 15, "stock": 50},
        {"name": "Desk Chair", "price": 250, "stock": 0},
        {"name": "Premium Keyboard", "price": 180, "stock": 3}
    ]

    print("--- 1. Standard Filtering inside a Loop ---")
    print("In-stock premium items (over $100):")
    for item in inventory:
        if item["stock"] > 0 and item["price"] > 100:
            print(f" - {item['name']}: ${item['price']}")


    print("\n--- 2. Skipping Iterations with 'continue' ---")
    print("Skipping out-of-stock items entirely:")
    for item in inventory:
        if item["stock"] == 0:
            continue  # Skips directly to the next item in the loop
        print(f" - {item['name']} is available ({item['stock']} left)")


    print("\n--- 3. Premature Exit with 'break' ---")
    target_budget = 400
    current_total = 0
    purchased_items = []

    print(f"Buying items sequentially until budget limit (${target_budget}) is reached:")
    for item in inventory:
        if item["stock"] == 0:
            continue
            
        if current_total + item["price"] > target_budget:
            print(f" ! Cannot afford {item['name']}. Stopping purchase loop.")
            break  # Exits the loop entirely
            
        current_total += item["price"]
        purchased_items.append(item["name"])
        
    print(f"Final Cart: {purchased_items} | Total Spent: ${current_total}")


    print("\n--- 4. Classifying Data with if-elif-else ---")
    for item in inventory:
        if item["price"] >= 500:
            tier = "Luxury"
        elif item["price"] >= 100:
            tier = "Standard"
        else:
            tier = "Budget"
        print(f" - {item['name']} falls under the [{tier}] tier.")


    print("\n--- 5. The Loop-Else Structure ---")
    # The 'else' block runs ONLY if the loop finishes without hitting a 'break'
    search_keyword = "Tablet"
    print(f"Searching for item: '{search_keyword}'")
    
    for item in inventory:
        if item["name"] == search_keyword:
            print(f" Found it! {item['name']} costs ${item['price']}")
            break
    else:
        print(f" Result: '{search_keyword}' was not found in our inventory.")


if __name__ == "__main__":
    main()
