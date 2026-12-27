import time
import pandas as pd
from ai_analyser import analyse_message

# Load all customer messages
messages = pd.read_csv("customer_messages.csv")
results = []

def analyse_with_retry(message, attempts=3):
    # Try up to 3 times before giving up
    for attempt in range(attempts):
        try:
            return analyse_message(message)
        except Exception as error:
            print("  Attempt", attempt + 1, "failed:", error)
            time.sleep(20)
    raise Exception("All attempts failed")
    
# Analyse each message with the AI
for index, row in messages.iterrows():
    print("Analysing message", row["id"], "...")

    try:
        result = analyse_with_retry(row["message"])
        results.append({
            "id": row["id"],
            "message": row["message"],
            "expected_category": row["expected_category"],
            "ai_category": result["category"],
            "urgency": result["urgency"],
            "reply": result["reply"],
        })
    except Exception as error:
        print("  Error:", error)

    # Wait a bit so we stay inside the free tier limit
    time.sleep(13)

# Save all results to a new CSV file
results_df = pd.DataFrame(results)
results_df.to_csv("results.csv", index=False, encoding="utf-8-sig")

# Eval: how many did the AI get right?
correct = (results_df["expected_category"] == results_df["ai_category"]).sum()
total = len(results_df)
print(f"\nAccuracy: {correct}/{total} = {correct / total * 100:.0f}%")

