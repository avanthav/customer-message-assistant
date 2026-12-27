import html
import streamlit as st
import pandas as pd
from ai_analyser import analyse_message

st.set_page_config(page_title="Customer Message Assistant", page_icon="💬", layout="wide")

# ---------- Custom styles ----------
# The cards and reply box keep a light background in both themes, so they must set
# their own dark text colour. Everything else inherits the text colour of the theme.
st.html("""
<style>
/* Page: comfortable line length, less empty space on top */
.stMainBlockContainer {max-width:1040px; padding-top:4.5rem;}
.stMain h1 {font-size:2.25rem; padding:0 0 4px;}
.stMain h2 {font-size:1.5rem; padding:16px 0 12px;}
.stMain h3 {font-size:1.1rem; padding:8px 0 12px;}
.subtitle {font-size:1.1rem; line-height:1.6; max-width:60ch; opacity:0.85; margin-bottom:12px;}
.hint {font-size:0.9rem; line-height:1.5; opacity:0.85;}

/* Sample messages as chips */
.st-key-samples button {border-radius:999px; padding:4px 16px; min-height:36px;}
.st-key-samples button:hover, .st-key-samples button:active {color:inherit; border-color:#1E6F5C; background:rgba(30,111,92,0.15);}

/* Results */
.empty {border:1px dashed rgba(128,128,128,0.6); border-radius:16px; padding:32px 24px; text-align:center; line-height:1.6;}
.empty-title {font-weight:600; font-size:1.05rem;}
.cards {display:grid; grid-template-columns:repeat(auto-fit, minmax(220px, 1fr)); gap:16px;}
.card {background:#FFFFFF; color:#0F172A; border:1px solid #E2E8F0; border-radius:16px; padding:20px 24px;}
.label {color:#475569; font-size:0.9rem; margin-bottom:8px;}
.value {font-size:1.4rem; font-weight:600; line-height:1.4;}
.badge {display:inline-block; padding:4px 14px; border-radius:999px; font-weight:600; font-size:0.95rem;}
.high {background:#FDE8E8; color:#B42318;}
.medium {background:#FEF3E2; color:#B54708;}
.low {background:#E7F6EC; color:#027A48;}
.reply {background:#F0F7F5; color:#0F172A; border-left:4px solid #1E6F5C; border-radius:12px; padding:16px 20px; font-size:1.05rem; line-height:1.7; white-space:pre-line;}
</style>
""")

CATEGORY_LABELS = {
    "loan_enquiry": "💰 Loan enquiry",
    "payment_issue": "💳 Payment issue",
    "complaint": "😠 Complaint",
    "account_request": "🗂️ Account request",
    "general": "💬 General",
}

SAMPLES = {
    "Lost card (සිංහල)": "මගේ ATM card එක නැති වුණා. ඉක්මනට block කරන්න.",
    "Payment failed": "My online payment failed but the money was deducted from my bank.",
    "Loan question": "Can I settle my loan early? Is there a penalty?",
    "Complaint (සිංහල)": "මට ලැබුණු සේවාව ගොඩක් නරකයි. කවුරුත් call එකට උත්තර දෙන්නේ නැහැ.",
}

results = pd.read_csv("results.csv")
correct = (results["expected_category"] == results["ai_category"]).sum()
total = len(results)

# ---------- Sidebar ----------
with st.sidebar:
    st.title("💬 About")
    st.write("An AI assistant that reads customer messages in Sinhala or English, sorts them by category and urgency, and drafts a safe reply.")
    st.metric("Test accuracy", f"{correct / total * 100:.0f}%", f"{correct} of {total} correct")
    st.markdown("**Built with:** Python · Gemini API · pandas · Streamlit")
    st.markdown("[View code on GitHub](https://github.com/avanthav/customer-message-assistant)")
    st.caption("Sample data only. No real customer information is used.")

# ---------- Header ----------
st.title("Customer Message Assistant")
st.html('<div class="subtitle">Sort a customer message by category and urgency, and get a polite reply in the same language.</div>')

# ---------- Message input ----------
if "message" not in st.session_state:
    st.session_state.message = ""
if "analysis" not in st.session_state:
    st.session_state.analysis = None

def use_sample(text):
    st.session_state.message = text

st.html('<div class="hint">Try a sample message</div>')
with st.container(key="samples", horizontal=True, gap="small"):
    for label, text in SAMPLES.items():
        st.button(label, on_click=use_sample, args=(text,))

st.text_area("Customer message", key="message", height=140, placeholder="Paste a customer message here")
st.html('<div class="hint">Write in Sinhala or English. Leave out passwords, PINs, NIC numbers and account numbers.</div>')

if st.button("Analyse message", type="primary"):
    message = st.session_state.message
    st.session_state.analysis = None
    if message.strip() == "":
        st.warning("Please enter a message first.")
    else:
        with st.spinner("AI is analysing..."):
            try:
                st.session_state.analysis = {"message": message, "result": analyse_message(message)}
            except Exception as error:
                st.error(f"Something went wrong: {error}")

# ---------- Result ----------
st.header("Result")
analysis = st.session_state.analysis

# Only show a result that belongs to the message currently in the text box
if analysis and analysis["message"] == st.session_state.message:
    result = analysis["result"]
    category = html.escape(CATEGORY_LABELS.get(result["category"], result["category"]))
    urgency = html.escape(result["urgency"])
    reply = html.escape(result["reply"])

    st.html(f'''<div class="cards">
        <div class="card"><div class="label">Category</div><div class="value">{category}</div></div>
        <div class="card"><div class="label">Urgency</div><span class="badge {urgency}">{urgency.capitalize()}</span></div>
    </div>''')
    st.subheader("Suggested reply")
    st.html(f'<div class="reply">{reply}</div>')
else:
    st.html('''<div class="empty">
        <div class="empty-title">No analysis yet</div>
        <div class="hint">Paste a message or pick a sample, then select Analyse message. The category, urgency and suggested reply will appear here.</div>
    </div>''')

# ---------- Dashboard ----------
st.divider()
st.header("Dashboard")
st.html('<div class="hint">How the AI performed on the labelled sample messages.</div>')

c1, c2 = st.columns([1, 2])
with c1:
    st.metric("Messages tested", total)
    st.metric("Accuracy", f"{correct / total * 100:.0f}%")
with c2:
    st.markdown("**Messages per category**")
    st.bar_chart(results["ai_category"].map(lambda c: CATEGORY_LABELS.get(c, c)).value_counts(), color="#1E6F5C", horizontal=True, x_label="", y_label="")

with st.expander("See all analysed messages"):
    st.dataframe(results, hide_index=True)
