import streamlit as st
import pandas as pd
from ai_analyser import analyse_message

st.set_page_config(page_title="Customer Message Assistant", page_icon="💬")

st.title("Customer Message Assistant")
st.write("AI-powered customer message analysis for Sinhala and English messages.")

# --- Part 1: Analyse a new message ---
st.header("Analyse a message")
message = st.text_area("Paste a customer message (Sinhala or English):")

if st.button("Analyse"):
    if message.strip() == "":
        st.warning("Please enter a message first.")
    else:
        with st.spinner("AI is analysing..."):
            try:
                result = analyse_message(message)
                col1, col2 = st.columns(2)
                col1.metric("Category", result["category"])
                col2.metric("Urgency", result["urgency"])
                st.subheader("Suggested reply")
                st.info(result["reply"])
            except Exception as error:
                st.error(f"Something went wrong: {error}")

# --- Part 2: Dashboard ---
st.header("Dashboard")
results = pd.read_csv("results.csv")

correct = (results["expected_category"] == results["ai_category"]).sum()
total = len(results)
st.metric("AI accuracy", f"{correct / total * 100:.0f}%", f"{correct} of {total} correct")

st.subheader("Messages per category")
st.bar_chart(results["ai_category"].value_counts())

st.subheader("Analysed messages")
st.dataframe(results)