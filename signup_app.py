import datetime
import streamlit as st
import gspread

st.title("Get our latest offers")

name = st.text_input("Your name")
email = st.text_input("Your email")
phone = st.text_input("Your phone number (optional)")
interests = st.multiselect(
    "What are you interested in?",
    ["Gold", "Diamond", "Silver", "Wedding collection"],
)
consent = st.checkbox("Yes, I agree to receive offers. I can stop anytime.")

if st.button("Sign me up"):
    if not name or not email or "@" not in email:
        st.error("Please enter your name and a valid email.")
    elif not consent:
        st.error("Please tick the box to agree to offers.")
    else:
        gc = gspread.service_account(filename="key.json")
        sheet = gc.open("customers").sheet1
        sheet.append_row([
            name,
            email,
            phone,
            ", ".join(interests),
            "yes",
            datetime.date.today().isoformat(),
        ])
        st.success("Thank you! You are signed up.")