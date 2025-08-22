import streamlit as st
import random

# Page setup
st.set_page_config(page_title="Audit Issue 1 – Estimated Liabilities (Cell Phone Warranties)", layout="centered")

# --- Background Music ---
st.markdown(
    """
    <audio autoplay loop>
        <source src="https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3" type="audio/mpeg">
        Your browser does not support the audio element.
    </audio>
    """, unsafe_allow_html=True
)

# --- Title and Instructions ---
st.title("Critical Thinking Steps Refresher")
st.write("**Prompt to Student:** List the 3 critical thinking steps you will be applying (in the appropriate order).")

# Input fields for refresher test (3 steps)
step1 = st.text_input("1.", placeholder="______________________________")
step2 = st.text_input("2.", placeholder="______________________________")
step3 = st.text_input("3.", placeholder="______________________________")

# --- Audit Scenario ---
st.header("Audit Issue 1 – Estimated Liabilities (Cell Phone Warranties)")
st.subheader("Your Audit Assignment")
st.write("Verify the accuracy and completeness of the recorded liability for cell phone warranties.")

# Step 1 instructions
st.write("**Step 1**: Ask yourself: *What is the specific issue I need to resolve?*")
st.write("Generate 4 sub-questions (do not list audit procedures yet).")

# Student responses (4 lines)
resp1 = st.text_input("Response 1")
resp2 = st.text_input("Response 2")
resp3 = st.text_input("Response 3")
resp4 = st.text_input("Response 4")

# --- Hidden Word Bank ---
word_bank = [
    "historical defect rate",
    "relevance",
    "assumptions",
    "understating defect risk",
    "future expense exposure",
    "industry benchmark",
    "expert",
    "economic conditions",
    "management bias",
    "new model"
]

# --- Feedback Logic ---
feedback = []

responses = [resp1, resp2, resp3, resp4]
for i, r in enumerate(responses, start=1):
    if any(term in r.lower() for term in word_bank):
        feedback.append(f"Response {i}: ✅ Good point – you addressed a key risk factor.")
    elif len(r.strip()) > 0:
        feedback.append(f"Response {i}: 👍 Thanks for trying – consider being more specific.")
    else:
        feedback.append(f"Response {i}: (no response entered)")

# Display feedback
if st.button("Submit"):
    st.subheader("Feedback")
    for f in feedback:
        st.write(f)

    # --- Coin System ---
    coins = sum(1 for f in feedback if "✅" in f) + 0.5 * sum(1 for f in feedback if "👍" in f)
    st.success(f"You earned {coins} coins for this step! 🎉")


