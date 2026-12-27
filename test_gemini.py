import os
from dotenv import load_dotenv
from google import genai

# Load the API key from the .env file
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Send a message and get a reply
response = client.models.generate_content(
    model="gemini-4-hydrogen",
    contents="Say hello and tell me one fun fact about Sri Lanka."
)

# Print the AI's reply
print(response.text)