import pandas as pd

# Read the CSV file into a table (called a DataFrame)
messages = pd.read_csv("customer_messages.csv")

# Show the first 5 rows
print(messages.head())

# Show how many messages there are
print("Total messages:", len(messages))

# Go through each massage one by one
for index, row in messages.iterrows():
  print("Message", row["id"], "->", row["expected_category"])

  # Count how many messages are in each category
print("\nMessages per category:")
print(messages["expected_category"].value_counts())