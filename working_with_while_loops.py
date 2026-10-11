
"""
Python For Loops Comprehensive Reference Script
This script is structured to run sequentially without errors, demonstrating 
the core methods for iterating over data structures in Python.
"""

def main():
    print("--- 1. Basic Sequence Iteration ---")
    # Iterating over elements in a list
    programming_languages = ["Python", "JavaScript", "C++", "Go"]
    for language in programming_languages:
        print(f"Language: {language}")


    print("\n--- 2. Counter-Based Loops with range() ---")
    # Generating a sequence of numbers: range(start, stop, step)
    # This example counts from 10 down to 50, stepping by 10
    for number in range(10, 51, 10):
        print(f"Count: {number}")


    print("\n--- 3. Tracking Indexes with enumerate() ---")
    # Safe way to get both the index position and the value simultaneously
    servers = ["Production-01", "Staging-01", "Backup-01"]
    for index, server_name in enumerate(servers, start=1):
        print(f"Server #{index}: {server_name}")


    print("\n--- 4. Iterating Over Dictionary Key-Value Pairs ---")
    # Using .items() to pull out both keys and values cleanly
    system_status = {
        "CPU": "Normal",
        "Memory": "Warning",
        "Storage": "Critical"
    }
    for component, status in system_status.items():
        print(f"Component Check -> {component}: {status}")


    print("\n--- 5. Loop Control: Break and Continue ---")
    # continue skips to the next item; break exits the loop entirely
    data_stream = [20, 45, -1, 60, 999, 85]
    print(f"Processing data stream: {data_stream}")
    
    for value in data_stream:
        if value < 0:
            print(" - Negative value detected. Skipping iteration.")
            continue
        if value == 999:
            print(" - Emergency flag (999) detected. Terminating loop immediately.")
            break
        print(f" - Valid Data Processed: {value}")


    print("\n--- 6. List Comprehension Shortcut ---")
    # Single-line looping to transform an existing list into a new one
    celsius_temperatures = [0, 15, 22, 30]
    
    # Formula: (C * 9/5) + 32
    fahrenheit_temperatures = [(c * 9/5) + 32 for c in celsius_temperatures]
    
    print(f"Original (Celsius):    {celsius_temperatures}")
    print(f"Transformed (Fahrenheit): {fahrenheit_temperatures}")


if __name__ == "__main__":
    main()
