import os
import json
from dotenv import load_dotenv
from google import genai

# Load the API key and connect to Gemini
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# The categories the AI can choose from
CATEGORIES = ["loan_enquiry", "payment_issue", "complaint", "account_request", "general"]

def analyse_message(message):
    # The instructions we give to the AI (the prompt)
    prompt = f"""You are a customer service assistant for a finance company in Sri Lanka.

Read the customer message below and return JSON with exactly these keys:
- "category": one of {CATEGORIES}
- "urgency": one of ["low", "medium", "high"]
- "reply": a short, polite reply in the same language as the message

Never ask the customer to share passwords, PINs, NIC numbers or account numbers in a message. For urgent issues like a lost card, tell them to call the hotline or visit a branch.
Customer message:

{message}
"""

    # Send the prompt to Gemini and ask for JSON back
    response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=prompt,
        config={"response_mime_type": "application/json"},
    )

    # Turn the AI's JSON text into a Python dictionary
    return json.loads(response.text)


# Test with one message (runs only when we run this file directly)
if __name__ == "__main__":
    result = analyse_message("My online payment failed but the money was deducted from my bank.")
    print("Category:", result["category"])
    print("Urgency:", result["urgency"])
    print("Reply:", result["reply"])    