# Customer Message Assistant

An AI-powered assistant for a finance company that reads customer messages in **Sinhala or English**, classifies them by category and urgency, and drafts a polite reply in the same language.

**Live demo:** https://customer-message-assistant-nwlyvcpdlglonpyhldt2sw.streamlit.app

## Features

- **Message analysis:** paste a customer message and get its category, urgency and a suggested reply
- **Bilingual:** works with Sinhala and English messages, and replies in the same language
- **Dashboard:** shows the AI's accuracy, messages per category and all analysed results
- **Security guardrail:** the AI never asks customers for passwords, PINs, NIC numbers or account numbers, and points urgent issues (like a lost card) to the hotline or a branch

## Categories

| Category | Example |
|---|---|
| `loan_enquiry` | "Can I settle my loan early? Is there a penalty?" |
| `payment_issue` | "My online payment failed but the money was deducted." |
| `complaint` | "Your branch staff were very rude to me today." |
| `account_request` | "I lost my passbook. What should I do?" |
| `general` | "Is your branch open on Sunday?" |

## Evaluation

The assistant was tested on a set of sample Sinhala and English customer messages, each labelled with the correct category (`customer_messages.csv`). `run_eval.py` compares the AI's category with the expected one.

**Result: 95% category accuracy (19 of 20 messages categorised correctly)** with `gemini-3.1-flash-lite`, on 27 December 2026.

The one miss was a question about fixed deposit interest rates, labelled `general` but categorised as `loan_enquiry`. Results can vary slightly between runs: the previous run with the same model scored 18 of 20.

The score covers the category only. Urgency and reply quality are not scored. In this run, one English message got a reply in Sinhala.

All sample messages are made up. No real customer data is used.

## How it works

1. A customer message is sent to the **Gemini API** (`gemini-3.1-flash-lite`) with a prompt that defines the role, the categories and the expected JSON output
2. The AI returns JSON with `category`, `urgency` and `reply`
3. The result is shown in a **Streamlit** web app

The evaluation script includes **error handling and retry logic**, because the free API tier can return temporary `503` (server busy) or `429` (quota) errors.

## Tech stack

- **Python**
- **Gemini API**, model `gemini-3.1-flash-lite` (`google-genai` library)
- **pandas** for data handling and analysis
- **Streamlit** for the web app, deployed on Streamlit Community Cloud
- **python-dotenv** to keep the API key out of the code

## Project structure

```
customer-message-assistant/
├── app.py                  # Streamlit web app
├── ai_analyser.py          # Core AI function: analyse_message()
├── run_eval.py             # Runs all sample messages and calculates accuracy
├── customer_messages.csv   # Sample messages with expected categories
├── results.csv             # Saved AI results used by the dashboard
├── analyse.py              # pandas data exploration
├── test_gemini.py          # Simple API connection test
└── requirements.txt
```

## Run it locally

1. Clone the repository and open the folder
2. Create and activate a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install the libraries:
   ```
   pip install -r requirements.txt
   ```
4. Create a `.env` file with your Gemini API key (free from Google AI Studio):
   ```
   GEMINI_API_KEY=your-key-here
   ```
5. Start the app:
   ```
   streamlit run app.py
   ```

## Author

**Chamuditha Avantha**, AI-native developer and UI/UX designer
[Portfolio](https://avantha.dev) · [LinkedIn](https://linkedin.com/in/chamuditha-avantha-a53268249) · [GitHub](https://github.com/avanthav)
