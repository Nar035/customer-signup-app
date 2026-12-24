Signup User
A small Streamlit project for a shop owner. Customers sign up and opt in to offers, their details are saved in a Google Sheet, and the owner can then email an offer to everyone who agreed.

Files
• signup_app.py – the customer signup page. It collects name, email, phone (optional), interests (Gold, Diamond, Silver, Wedding collection) and a consent checkbox, then adds a row to the customers Google Sheet with the signup date.


<img width="1359" height="622" alt="image" src="https://github.com/user-attachments/assets/0f660909-a622-4cf5-976a-ec2d05220669" />

• offer_app.py – the owner’s page. It reads the sheet, keeps only customers who said yes to consent, and can filter by interest. It shows how many will receive the offer and a preview, then emails everyone after the owner ticks a confirmation box and clicks Send offer.


<img width="1023" height="640" alt="image" src="https://github.com/user-attachments/assets/af2033af-2200-46c8-b9d8-02146f0fffe5" />


Requirements
• Python 3.9 or newer
• streamlit
• gspread
• A Gmail account with an app password, used to send the offer emails

Install them with:
pip install streamlit gspread

Setup
Create a Google Cloud service account and download its credentials as key.json.
Create a Google Sheet named customers and share it with the service account’s email address. The first row holds the column headers, including name, email, interests and consent.
Put key.json in the same folder as the app files.
Set two environment variables: GMAIL_ADDRESS (the sending address) and GMAIL_APP_PASSWORD (a Gmail app password, not your normal password).


Important: key.json is private. Never upload it to GitHub.


Run
streamlit run signup_app.py
streamlit run offer_app.py
Then open http://localhost:8501/ in your browser.
