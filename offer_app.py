import os
import smtplib
from email.message import EmailMessage

import gspread
import streamlit as st

st.title("Offer Sender")

offer = st.text_area("Type your offer", "Get 20% off on all items this weekend.")

gc = gspread.service_account(filename="key.json")
sheet = gc.open("customers").sheet1
customers = sheet.get_all_records()

needed = {"name", "email", "consent"}
if not customers or not needed.issubset(customers[0].keys()):
    st.error("The sheet must have these columns: name, email, consent.")
    st.stop()

interest = st.selectbox(
    "Send to",
    ["Everyone", "Gold", "Diamond", "Silver", "Wedding collection"],
)

wanted = [c for c in customers if str(c["consent"]).strip().lower() == "yes"]
if interest != "Everyone":
    wanted = [c for c in wanted if interest in str(c.get("interests", ""))]

st.write(f"{len(wanted)} will receive it, out of {len(customers)} in the sheet.")

if wanted:
    st.subheader("Preview of the first message")
    st.info(f"Hello {wanted[0]['name']}, {offer} Reply STOP to unsubscribe.")

checked = st.checkbox("I checked the message and the list")

if st.button("Send offer", disabled=not checked or not wanted):
    sender = os.environ["GMAIL_ADDRESS"]
    password = os.environ["GMAIL_APP_PASSWORD"]

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender, password)
        for c in wanted:
            msg = EmailMessage()
            msg["Subject"] = "A special offer for you"
            msg["From"] = sender
            msg["To"] = c["email"]
            msg.set_content(
                f"Hello {c['name']}, {offer} Reply STOP to unsubscribe."
            )
            server.send_message(msg)

    st.success(f"Sent to {len(wanted)} customers.")