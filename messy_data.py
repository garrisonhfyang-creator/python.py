import pandas as pd

# 1. Create a messy dataset (simulating data loaded from a file)
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'Alice', 'David'],
    'Age': [25, 30, None, 25, 42],
    'City': ['New York', 'new york', 'Chicago', 'New York', '  london ']
}
df = pd.DataFrame(data)

print("--- Original Messy Data ---")
print(df)

# 2. Remove exact duplicate rows
df = df.drop_duplicates()

# 3. Fill missing values (e.g., replace missing Age with the average age)
mean_age = df['Age'].mean()
df['Age'] = df['Age'].fillna(mean_age)

# 4. Clean up text formatting (remove extra spaces and make title case)
df['City'] = df['City'].str.strip().str.title()

print("\n--- Cleaned Data ---")
print(df)